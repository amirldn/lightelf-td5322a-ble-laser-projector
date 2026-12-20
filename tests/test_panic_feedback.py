"""Panic delivery and the phone's actual JavaScript. Fake laser only; no browser dependencies."""

import asyncio
import json
import shutil
import subprocess
import unittest
from pathlib import Path

from lightelf.live import LiveRunner, SimLink, VirtualClock
from lightelf.protocol import power_command
from tests.stub_plan import StubPlan


def runner_with(link_class=SimLink):
    clock = VirtualClock(-7200)
    link = link_class(clock, connect_seconds=0)
    runner = LiveRunner(StubPlan(hard=lambda: [], locks=[]), clock, link, end=-6000, log=lambda m: None)
    return runner, link


class PanicDeliveryTests(unittest.TestCase):
    def test_restored_panic_is_unconfirmed_until_reconnected(self):
        runner, _ = runner_with()
        runner.panicked = True  # The crash-relaunch path restores intent, not proof of delivery.
        self.assertEqual(runner.status().get('panic_delivery'), 'unknown')

    def test_failed_off_is_not_reported_as_sent(self):
        runner, _ = runner_with()
        asyncio.run(runner._command('!'))
        self.assertTrue(runner.panicked)
        self.assertEqual(runner.status().get('panic_delivery'), 'failed')

    def test_off_stays_pending_until_the_write_finishes(self):
        async def check():
            entered, release = asyncio.Event(), asyncio.Event()

            class DelayedLink(SimLink):
                async def send(self, command):
                    entered.set()
                    await release.wait()
                    await super().send(command)

            runner, link = runner_with(DelayedLink)
            link.connected = runner.link_up = True
            command = asyncio.create_task(runner._command('!'))
            await entered.wait()
            pending = runner.status().get('panic_delivery')
            release.set()
            await command
            self.assertEqual(pending, 'pending')
            self.assertEqual(runner.status().get('panic_delivery'), 'sent')
            self.assertEqual(link.sent[-1][2], power_command(False, cmd_new_type=False))

        asyncio.run(check())

    def test_link_loss_invalidates_a_previously_sent_off(self):
        runner, link = runner_with()
        link.connected = runner.link_up = True
        asyncio.run(runner._command('!'))
        runner._dropped()
        self.assertEqual(runner.status().get('panic_delivery'), 'failed')

    def test_reconnect_resends_off_and_updates_delivery(self):
        runner, link = runner_with()
        runner.panicked = True
        asyncio.run(runner._connect())
        self.assertEqual(runner.status().get('panic_delivery'), 'sent')
        self.assertEqual(link.sent[-1][2], power_command(False, cmd_new_type=False))

    def test_resume_clears_panic_delivery(self):
        runner, link = runner_with()
        link.connected = runner.link_up = True

        async def check():
            await runner._command('!')
            await runner._command('r')

        asyncio.run(check())
        self.assertFalse(runner.panicked)
        self.assertIsNone(runner.status().get('panic_delivery'))


# Execute the whole page script, including real event handlers, with fake DOM/network/timers.
# In particular, do not test strings in the source: assert what a host would actually see.
HARNESS = r"""
const vm = require('node:vm');
const assert = require('node:assert/strict');
const elements = new Map(), timers = new Map();
let nextTimer = 0;
function element() {
  const e = {textContent:'', className:'', children:[], hidden:false, value:'', events:{},
    addEventListener(k, fn) { this.events[k] = fn; },
    setAttribute() {}, append() {}, scrollIntoView() {}, focus() {}, blur() {}};
  e.classList = {
    add(k) { if (!this.contains(k)) e.className += ' ' + k; },
    remove(k) { e.className = e.className.split(' ').filter(x => x !== k).join(' '); },
    contains(k) { return e.className.split(' ').includes(k); },
    toggle(k, on) { (on ? this.add : this.remove).call(this, k); }
  };
  return e;
}
const document = {hidden:false, body:element(), addEventListener() {}, querySelectorAll:()=>[],
  createElement:element, getElementById(id) {
    if (!elements.has(id)) elements.set(id, element());
    return elements.get(id);
  }};
const ctx = vm.createContext({document, localStorage:{}, navigator:{}, AbortController,
  setTimeout(fn, ms) { const id=++nextTimer; timers.set(id,{fn,ms}); return id; },
  clearTimeout(id) { timers.delete(id); }, setInterval() {}, scrollTo() {}, confirm:()=>true,
  fetch:()=>new Promise(()=>{}), console});
const status = {panicked:false, panic_delivery:null, link_up:true, wall:1800000000, t:-7200,
  now:null, controls:null, music:null, govee:null, claude:{count:0,running:false},
  apply:{stage:'idle'}, recent:[], log:[]};
const el = id => document.getElementById(id);
const response = reply => ({ok:true,json:async()=>({reply})});
const run = source => vm.runInContext(source, ctx);
"""


@unittest.skipUnless(shutil.which('node'), 'Node is needed to execute the phone page script')
class PanicPageTests(unittest.TestCase):
    def page(self, scenario):
        html = (Path(__file__).resolve().parents[1] / 'tools/console.html').read_text()
        script = html.split('<script>', 1)[1].split('</script>', 1)[0]
        program = (HARNESS + '\nrun(' + json.dumps(script) + ');\n'
                   + "run('poll = async () => {};');\n"
                   + "ctx.status = status; run('render(status)');\n"
                   + '(async()=>{\n' + scenario
                   + '\n})().catch(e=>{console.error(e);process.exitCode=1});\n')
        result = subprocess.run([shutil.which('node')], input=program, text=True, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_request_is_visible_before_the_command_returns(self):
        self.page("""
          run("send('!', 'Laser off')");
          assert.match(el('banner').textContent, /requested|waiting/i);
          assert.doesNotMatch(el('banner').textContent, /is switched off/i);
        """)

    def test_queued_off_never_looks_like_success(self):
        self.page("""
          ctx.fetch=async()=>response(['queued: the night is busy sending a look']);
          await run("send('!', 'Laser off')");
          assert.match(el('toast').textContent, /queued/i);
          assert.match(el('banner').textContent, /queued|waiting/i);
          assert.doesNotMatch(el('toast').textContent, /^Laser off$/);
        """)

    def test_failed_off_is_a_persistent_physical_switch_warning(self):
        self.page("""
          ctx.fetch=async()=>response(['!!!!! PANIC NOT DELIVERED: the link is down.']);
          await run("send('!', 'Laser off')");
          assert.equal(el('toast').classList.contains('bad'),true);
          run("render({...status,panicked:true,link_up:false,panic_delivery:'failed'})");
          assert.match(el('banner').textContent, /switch.*off at the wall/i);
          assert.doesNotMatch(el('banner').textContent, /is switched off/i);
        """)

    def test_sent_off_still_asks_for_a_dark_wall_check(self):
        self.page("""
          ctx.fetch=async()=>response(["PANIC: laser powered off; hard cues suppressed until 'r'"]);
          await run("send('!', 'Laser off')");
          assert.match(el('toast').textContent, /command sent/i);
          run("render({...status,panicked:true,panic_delivery:'sent'})");
          assert.match(el('banner').textContent, /command sent/i);
          assert.match(el('banner').textContent, /check.*dark/i);
        """)

    def test_network_failure_keeps_delivery_unconfirmed(self):
        self.page("""
          ctx.fetch=async()=>{throw new Error('offline')};
          await run("send('!', 'Laser off')");
          run('render(status)');
          assert.match(el('banner').textContent, /unconfirmed|not confirmed/i);
          assert.match(el('banner').textContent, /switch.*off at the wall/i);
          assert.equal(el('toast').classList.contains('bad'),true);
        """)

    def test_resumed_status_clears_a_previous_warning(self):
        self.page("""
          run("render({...status,panicked:true,panic_delivery:'failed'})");
          run('render(status)');
          assert.equal(el('banner').className, 'banner');
        """)

    def test_fresh_live_status_clears_a_completed_off_reply(self):
        self.page("""
          ctx.fetch=async()=>response(["PANIC: laser powered off; hard cues suppressed until 'r'"]);
          await run("send('!')");
          run('render(status)');
          assert.equal(el('banner').className, 'banner');
        """)

    def test_old_panic_status_cannot_hide_a_new_request(self):
        self.page("""
          run("send('!')");
          run("render({...status,panicked:true,panic_delivery:'sent'})");
          assert.match(el('banner').textContent, /requested|waiting/i);
        """)

    def test_releasing_a_completed_hold_does_not_resume(self):
        self.page("""
          const commands=[];
          ctx.fetch=async(path,opts)=>{
            commands.push(JSON.parse(opts.body).line);
            return response(["PANIC: laser powered off; hard cues suppressed until 'r'"]);
          };
          el('panic').events.pointerdown({preventDefault(){}});
          [...timers.values()].find(t=>t.ms===1000).fn();
          await Promise.resolve(); await Promise.resolve();
          run("render({...status,panicked:true,panic_delivery:'sent'})");
          el('panic').events.pointerdown({isPrimary:false,preventDefault(){}});
          el('panic').events.pointerup({isPrimary:false});
          el('panic').events.pointerup();
          el('panic').events.click();
          assert.deepEqual(commands,['!']);
          el('panic').events.pointerdown({preventDefault(){}});
          el('panic').events.click();
          assert.deepEqual(commands,['!','r']);
        """)

    def test_an_off_press_cannot_resume_if_someone_else_panics(self):
        self.page("""
          el('panic').events.pointerdown({preventDefault(){}});
          run("render({...status,panicked:true,panic_delivery:'sent'})");
          el('panic').events.pointerup();
          let commands=0;
          ctx.fetch=async()=>{commands++; return response([]);};
          el('panic').events.click();
          assert.equal(commands,0);
        """)

    def test_unanswered_panic_request_times_out_with_a_warning(self):
        self.page("""
          ctx.fetch=(path,opts)=>new Promise((resolve,reject)=>{
            if(opts.signal) opts.signal.addEventListener('abort',()=>reject(new Error('aborted')));
          });
          const request=run("send('!', 'Laser off')");
          const timeout=[...timers.values()].find(t=>t.ms>=8000 && t.ms<=15000);
          assert.ok(timeout,'An unanswered request needs a bounded timeout');
          timeout.fn(); await request;
          assert.match(el('banner').textContent,/switch.*off at the wall/i);
        """)


if __name__ == '__main__':
    unittest.main()
