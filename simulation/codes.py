"""Coding tables fixed in protocol.md before the European rows of the data were inspected."""

# Check A: 1848 code of the polity governing each interwar state's capital in 1848.
# R = revolution defeated, S = reform retained, N = no episode.
CODES_1848 = {
    "ALBANIA": "N",
    "AUSTRIA": "R",
    "BELGIUM": "S",
    "BULGARIA": "N",
    "CZECHOSLOVAKIA": "R",
    "DENMARK": "S",
    "ESTONIA": "N",
    "FINLAND": "N",
    "FRANCE": "R",
    "GERMANY": "R",
    "GREECE": "N",
    "HUNGARY": "R",
    "IRELAND": "N",
    "ITALY": "R",
    "LATVIA": "N",
    "LITHUANIA": "N",
    "LUXEMBOURG": "S",
    "NETHERLANDS": "S",
    "NORWAY": "N",
    "POLAND": "N",
    "PORTUGAL": "N",
    "ROMANIA": "R",
    "SPAIN": "N",
    "SWEDEN": "N",
    "SWITZERLAND": "S",
    "UNITED KINGDOM": "N",
    "USSR": "N",
    "YUGOSLAVIA": "N",
}

# The seven contested codings and their alternatives (protocol.md, table).
ALTERNATIVES = {
    "FRANCE": "S",
    "GERMANY": "S",
    "ITALY": "S",
    "IRELAND": "R",
    "POLAND": "R",
    "SPAIN": "R",
    "YUGOSLAVIA": "R",
}

MICROSTATES = {"ANDORRA", "LIECHTENSTEIN", "MONACO", "SAN MARINO"}

# BMR spellings that differ from the table keys.
NAME_MAP = {
    "UNITED KINGDOM": "UNITED KINGDOM",
    "RUSSIA": "USSR",
    "SOVIET UNION": "USSR",
    "USSR": "USSR",
    "GERMANY": "GERMANY",
    "GERMANY, WEST": "GERMANY",
    "YUGOSLAVIA": "YUGOSLAVIA",
    "SERBIA": "YUGOSLAVIA",
    "CZECHOSLOVAKIA": "CZECHOSLOVAKIA",
    "CZECH REPUBLIC": "CZECHOSLOVAKIA",
}

# Check B: belligerents with mass mobilisation, or occupied belligerents (Andersson-Brambor names).
BELLIGERENT_WW1 = {
    "Austria", "Belgium", "France", "Germany", "Italy", "Portugal", "United Kingdom",
    "United States", "Canada", "Australia", "New Zealand",
}
BELLIGERENT_WW2 = {
    "Australia", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Italy",
    "Japan", "Netherlands", "New Zealand", "Norway", "United Kingdom", "United States",
}
EXCLUDED_WW2 = {"Austria"}

WINDOWS = {
    "ww1": {"in_war": (1913, 1918), "pre": (1909, 1913), "post": (1920, 1924)},
    "ww2": {"in_war": (1938, 1944), "pre": (1934, 1938), "post": (1947, 1951)},
}
MIN_YEARS_IN_WINDOW = 3
