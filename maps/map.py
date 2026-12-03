from entities.core import Core

class Map:
    # This is providing the files directory so main can be run from anywhere
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    MAP_DESIGN_PATH = os.path.join(BASE_DIR, "map_designs","map_01.txt") # will need to move this inside init when adding more maps
    SETTINGS_PATH = os.path.join(BASE_DIR, "config", "settings.json")
    VALID_SYMBOLS = {"S", "C", "-", "|", " "}

    def __init__ (self):
        # Gets map design and converts to string
        with open(MAP_DESIGN_PATH, "r") as file:
            map_design = file.read()

        # Reads config settings
        with open(SETTINGS_PATH, "r") as file:
            settings = json.load(file)

