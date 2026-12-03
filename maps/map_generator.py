import json
import os

# This is providing the files directory so main can be run from anywhere
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MAP_DESIGN_PATH = os.path.join(BASE_DIR, "map_designs","map_01.txt")
SETTINGS_PATH = os.path.join(BASE_DIR, "config", "settings.json")
valid_symbols = {"S", "C", "-", "|", " "}

# Gets map design and converts to string
with open(MAP_DESIGN_PATH, "r") as file:
    map_design = file.read()

# Reads config settings
with open(SETTINGS_PATH, "r") as file:
    settings = json.load(file)

def generate_map():
    # Split map into rows
    map_rows = map_design.splitlines()

    # Getting map dimensions
    map_height = len(map_rows) + 1
    map_width = 0
    # Finds longest row for map_width
    for row in map_rows:
        map_width = max(map_width, len(row) + 1) # + 1 for padding

    # Checking map validity
    map_valid = True
    if not validate_map(settings, map_rows, map_width, map_height):
        print("WRONG MAP")
        return

    # Collecting map data
    path_coordinates = {}
    for row_index, row in enumerate(map_rows):
        for col_index, coordinate in enumerate(row):
            if coordinate == 'S':
                spawn = (row_index, col_index)
            if coordinate == 'C':
                core = (row_index, col_index)
            if coordinate in ('S', '-', 'C', '|'):
                # adding coordinate as key, and empty set as value
                path_coordinates[(row_index, col_index)] = []

    # Finding maze neighbours
    for row_index, col_index in path_coordinates:
        right_neighbour = (row_index, col_index + 1)
        if right_neighbour in path_coordinates:
            path_coordinates[(row_index, col_index)].append("right")

        left_neighbour = (row_index, col_index - 1)
        if left_neighbour in path_coordinates:
            path_coordinates[(row_index, col_index)].append("left")

        above_neighbour = (row_index - 1, col_index)
        if above_neighbour in path_coordinates:
            path_coordinates[(row_index, col_index)].append("up")

        below_neighbour = (row_index + 1, col_index)
        if below_neighbour in path_coordinates:
            path_coordinates[(row_index, col_index)].append("down")
    
    # Checking valid drawing
    for coordinate in path_coordinates:
        if len(path_coordinates[(coordinate)]) > 2:
            print(f"Path at {coordinate} has {len(path_coordinates[(coordinate)])} neighbours.")
            print("Max neighbours is 2.")
            return


    # Finding enemy route
    enemy_route = []
    coordinate = spawn

    while coordinate != core:
        directions = path_coordinates[(coordinate)]

        # If Spawn
        if coordinate == spawn:
            if directions == ['right']:
                right_move(enemy_route, settings["grid_width"])
                coordinate = (coordinate[0], coordinate[1] + 1)
            elif directions == ['left']:
                left_move(enemy_route, settings["grid_width"])
                coordinate = (coordinate[0], coordinate[1] - 1)
            elif directions == ['down']:
                down_move(enemy_route, settings["grid_height"])
                coordinate = (coordinate[0] + 1, coordinate[1])
            elif directions == ['up']:
                up_move(enemy_route, settings["grid_height"])
                coordinate = (coordinate[0] - 1, coordinate[1])
            continue


        # Horizontal
        if directions[0] == 'right' and directions[1] == 'left':
            if enemy_route[-1] == "RIGHT":
                right_move(enemy_route, settings["grid_width"])
                coordinate = (coordinate[0], coordinate[1] + 1)

            if enemy_route[-1] == "LEFT":
                left_move(enemy_route, settings["grid_width"])
                coordinate = (coordinate[0], coordinate[1] - 1)

        # Vertical
        elif directions[0] == 'up' and directions[1] == 'down':
            if enemy_route[-1] == "UP":
                up_move(enemy_route, settings["grid_height"])
                coordinate = (coordinate[0] - 1, coordinate[1])
            if enemy_route[-1] == "DOWN":
                down_move(enemy_route, settings["grid_height"])
                coordinate = (coordinate[0] + 1, coordinate[1])

        
        # Left Down Corner (┐)
        elif directions[0] == 'left' and directions[1] == 'down':
            if enemy_route[-1] == "RIGHT":
                right_move(enemy_route, settings["grid_width"] // 2)
                down_move(enemy_route, settings["grid_height"] // 2)
                coordinate = (coordinate[0] + 1, coordinate[1])
            
            if enemy_route[-1] == "UP":
                up_move(enemy_route, settings["grid_height"] // 2)
                left_move(enemy_route, settings["grid_width"] // 2)
                coordinate = (coordinate[0], coordinate[1] - 1)
        
        # Right Down Corner (┌)
        elif directions[0] == 'right' and directions[1] == 'down':
            if enemy_route[-1] == "LEFT":
                left_move(enemy_route, settings["grid_width"] // 2)
                down_move(enemy_route, settings["grid_height"] // 2)
                coordinate = (coordinate[0] + 1, coordinate[1])
            
            if enemy_route[-1] == "UP":
                up_move(enemy_route, settings["grid_height"] // 2)
                right_move(enemy_route, settings["grid_width"] // 2)
                coordinate = (coordinate[0], coordinate[1] + 1)

        
        # Right Up corner (└)
        elif directions[0] == 'right' and directions[1] == 'up':
            if enemy_route[-1] == "DOWN":
                down_move(enemy_route, settings["grid_height"] // 2)
                right_move(enemy_route, settings["grid_width"] // 2)
                coordinate = (coordinate[0], coordinate[1] + 1)
            if enemy_route[-1] == "LEFT":
                left_move(enemy_route, settings["grid_width"] // 2)
                up_move(enemy_route, settings["grid_height"] // 2)
                coordinate = (coordinate[0] - 1, coordinate[1])

        # Left Up corner (┘)
        elif directions[0] == 'left' and directions[1] == 'up':
            if enemy_route[-1] == "RIGHT":
                right_move(enemy_route, settings["grid_width"] // 2)
                up_move(enemy_route, settings["grid_height"] // 2)
                coordinate = (coordinate[0] - 1, coordinate[1])
            if enemy_route[-1] == "DOWN":
                down_move(enemy_route, settings["grid_height"] // 2)
                left_move(enemy_route, settings["grid_width"] // 2)
                coordinate = (coordinate[0], coordinate[1] - 1)


    # Creating Map
    physical_map = []

    # Getting dimensions
    render_width = settings["grid_width"] * map_width
    render_height = settings["grid_height"] * map_height

    # Making empty map
    for row in range(render_height):
        physical_row = []
        for column in range(render_width):
            physical_row.append(" ")
        physical_map.append(physical_row)

    # Building map
    for coordinate in path_coordinates:
        # Converts coordinate into cell in grid size
        # cell_y, cell_x represents to left? of grid?
        cell_y = coordinate[0] * settings["grid_height"]
        cell_x = coordinate[1] * settings["grid_width"]

        # Adding Spawn cell
        if coordinate == spawn:
            if "left" in path_coordinates[coordinate] or "right" in path_coordinates[coordinate]:
                fill_top(settings, physical_map, cell_y, cell_x)
                fill_bottom(settings, physical_map, cell_y, cell_x)

            if "up" in path_coordinates[coordinate] or "down" in path_coordinates[coordinate]:
                fill_left(settings, physical_map, cell_y, cell_x)
                fill_right(settings, physical_map, cell_y, cell_x)
            
            # Add Spawn
            if "right" in path_coordinates[coordinate]:
                physical_map[cell_y + settings["grid_height"] // 2][cell_x + 1] = 'S'
            if "left" in path_coordinates[coordinate]:
                physical_map[cell_y + settings["grid_height"] // 2][cell_x + settings["grid_width"] - 1] = 'S'
            if "down" in path_coordinates[coordinate]:
                physical_map[cell_y + 1][cell_x + settings["grid_width"] // 2] = 'S'
            if "up" in path_coordinates[coordinate]:
                physical_map[cell_y + settings["grid_height"]][cell_x + settings["grid_width"] // 2] = 'S'
                
            

        # Adding Core cell
        if coordinate == core:
            if "left" in path_coordinates[coordinate] or "right" in path_coordinates[coordinate]:
                fill_top(settings, physical_map, cell_y, cell_x)
                fill_bottom(settings, physical_map, cell_y, cell_x)
            
            if "up" in path_coordinates[coordinate] or "down" in path_coordinates[coordinate]:
                fill_left(settings, physical_map, cell_y, cell_x)
                fill_right(settings, physical_map, cell_y, cell_x)
            
            # Add Core
            physical_map[cell_y + 1 + settings["grid_height"] // 2][cell_x + settings["grid_width"] // 2] = 'C'

        # Horizontal pieces
        if "left" in path_coordinates[coordinate] and "right" in path_coordinates[coordinate]:
            # Top line
            fill_top(settings, physical_map, cell_y, cell_x)
            # Bottom line
            fill_bottom(settings, physical_map, cell_y, cell_x)
        
        # Vertical pieces
        if "up" in path_coordinates[coordinate] and "down" in path_coordinates[coordinate]:
            # Fills left of cell
            fill_left(settings, physical_map, cell_y, cell_x)

            # Fills right of cell
            fill_right(settings, physical_map, cell_y, cell_x)
        
        # Corners
        # Left down
        if "left" in path_coordinates[coordinate] and "down" in path_coordinates[coordinate]:
            fill_right(settings, physical_map, cell_y, cell_x)
            fill_top(settings, physical_map, cell_y, cell_x)
        
            physical_map[cell_y + 1][cell_x + settings["grid_width"] - 1] = '┐'
            physical_map[cell_y + settings["grid_height"] - 1][cell_x + 1] = '┐'
            physical_map[cell_y + 1][cell_x + settings["grid_width"]] = ' '
            physical_map[cell_y + settings["grid_height"]][cell_x + 1] = '|'

        # Up right
        if "right" in path_coordinates[coordinate] and "up" in path_coordinates[coordinate]:
            fill_left(settings, physical_map, cell_y, cell_x)
            fill_bottom(settings, physical_map, cell_y, cell_x)

            physical_map[cell_y + 1][cell_x + settings["grid_width"] - 1] = '└'
            physical_map[cell_y + settings["grid_height"] - 1][cell_x + 1] = '└'

            physical_map[cell_y + 1][cell_x + settings["grid_width"]] = '-'
            physical_map[cell_y + settings["grid_height"]][cell_x + 1] = ' '
        
        # Left Up
        if "left" in path_coordinates[coordinate] and "up" in path_coordinates[coordinate]:
            fill_right(settings, physical_map, cell_y, cell_x)
            fill_bottom(settings, physical_map, cell_y, cell_x)
            
            physical_map[cell_y + 1][cell_x + 1] = '┘'
            physical_map[cell_y + settings["grid_height"] - 1][cell_x + settings["grid_width"] - 1] = '┘'
            
            physical_map[cell_y + settings["grid_height"] - 1][cell_x + settings["grid_width"]] = ' '
            physical_map[cell_y + settings["grid_height"]][cell_x + settings["grid_width"] - 1] = ' ' 
        
        # Right Down
        if "right" in path_coordinates[coordinate] and "down" in path_coordinates[coordinate]:
            fill_left(settings, physical_map, cell_y, cell_x)
            fill_top(settings, physical_map, cell_y, cell_x)

            physical_map[cell_y + 1][cell_x + 1] = '┌'
            physical_map[cell_y + settings["grid_height"] - 1][cell_x + settings["grid_width"] - 1] = '┌'

            physical_map[cell_y + settings["grid_height"] - 1][cell_x + settings["grid_width"]] = '-'
            physical_map[cell_y + settings["grid_height"]][cell_x + settings["grid_width"] - 1] = '|'

    # Checking map
    for row in physical_map:
        for coordinate in row:
            print(coordinate, end="")
        print()

def validate_map(settings, map_rows, map_width, map_height):
    # Checking spawn and core
    spawn_count = map_design.count("S")
    if spawn_count != 1:
        map_valid = False
        print("Must have exactly one spawn (S)")
        return False
    core_count = map_design.count("C")
    if core_count != 1:
        map_valid = False
        print("Must have exactly one core (C)")
        return False

    if not check_map_width(settings, map_width):
        return False
    if not check_map_height(settings, map_height):
        return False
    if not check_symbols(map_rows, valid_symbols):
        return False
    
    return True

def check_row_length(map_rows, map_width):
    for row in map_rows:
        if len(row) != map_width:
            print("Error: All rows must be the same length")
            return False
    return True

def check_map_width(settings, map_width):
    if map_width * settings["grid_width"] + 2 > settings["max_width"]: # + 2 for padding
        print("Error: Map too wide for playing area")
        print(f"Max = {settings["max_width"] // settings["grid_width"]}, Yours = {map_width}")
        return False
    return True

def check_map_height(settings, map_height):
    if map_height * settings["grid_height"] + 2 > settings["max_height"]: # + 2 for padding
        print("Error: Map too tall for playing area")
        print(f"Max = {settings["max_height"] // settings["grid_height"]}, Yours = {map_height}")
        return False
    return True

def check_symbols(map_rows, valid_symbols):
    for row in map_rows:
        for coordinate in row:
            if coordinate not in valid_symbols:
                map_valid = False
                print(f"Invalid map character: {coordinate}")
                return False
    return True

# Drawing Map
def fill_top(settings, physical_map, cell_y, cell_x):
    for column in range(1, settings["grid_width"] + 1):
        try:
            physical_map[cell_y + 1][cell_x + column] = '-'
        except IndexError:
            pass

def fill_bottom(settings, physical_map, cell_y, cell_x):
    for column in range(1, settings["grid_width"] + 1):
        try:
            physical_map[cell_y + settings["grid_height"] - 1][cell_x + column] = '-'
        except IndexError:
            pass

def fill_left(settings, physical_map, cell_y, cell_x):
    for row in range(1, settings["grid_height"] + 1):
        try:
            physical_map[cell_y + row][cell_x + 1] = '|'
        except IndexError:
            pass

def fill_right(settings, physical_map, cell_y, cell_x):
    for row in range(1, settings["grid_height"] + 1):
        try:
            physical_map[cell_y + row][cell_x + settings["grid_width"] - 1] = '|'
        except IndexError:
            pass

def right_move(enemy_route, distance):
    for _ in range(distance):
        enemy_route.append("RIGHT")

def left_move(enemy_route, distance):
    for _ in range(distance):
        enemy_route.append("LEFT")

def down_move(enemy_route, distance):
    for _ in range(distance):
        enemy_route.append("DOWN")

def up_move(enemy_route, distance):
    for _ in range(distance):
        enemy_route.append("UP")

if __name__ == "__main__":
    generate_map()

