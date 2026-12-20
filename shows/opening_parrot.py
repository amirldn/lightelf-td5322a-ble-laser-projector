"""A single-stroke-style macaw above the opening's captions."""

from lightelf import art


def parrot() -> list[list[int]]:
    """Return the macaw's outline, folded wing, cheek and hooked bill."""
    body = [[63, 231], [49, 256], [28, 267], [1, 267], [-24, 257], [-44, 238],
            [-51, 213], [-54, 188], [-69, 155], [-68, 131], [-102, 11],
            [-80, 29], [-37, 106], [-14, 115], [10, 132], [29, 155],
            [38, 181], [36, 198], [52, 201], [62, 213]]
    wing = [[-29, 202], [-47, 192], [-56, 171], [-54, 148], [-48, 133],
            [-31, 144], [-11, 163], [-3, 186], [-11, 199], [-29, 202]]
    feathers = [[-48, 133], [-28, 165], [-19, 184]]
    cheek = [[64, 231], [45, 245], [25, 244], [9, 231], [10, 216], [29, 205], [50, 207], [62, 213]]
    eye = art.circle(7, cx=36, cy=230, segments=6)
    bill = [[63, 231], [84, 231], [101, 216], [106, 199], [101, 184], [93, 194],
            [83, 201], [69, 204], [62, 213]]
    toes = [[-13, 115], [1, 106], [16, 107], [22, 102]]
    return art.combine(
        art.to_points([body], art.COLORS["red"], steps=2),
        art.to_points([wing, feathers], art.COLORS["cyan"], steps=2),
        art.to_points([cheek, eye], art.COLORS["white"], steps=2),
        art.to_points([bill, toes], art.COLORS["yellow"], steps=2),
    )
