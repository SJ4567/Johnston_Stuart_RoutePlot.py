import os
# Imports 'os' module

# Controls the display
class GridMap:
    def __init__(self, width, height):
        self._map_data = [["[ ]" for _ in range(width)] for _ in range(height)]

    def show(self):
        for row in reversed(self._map_data):
            print("".join(row))

# Sets starting coordinate for the grid
    def place_marker(self, x_coord, y_coord):
        self._map_data[y_coord - 1][x_coord - 1] = "[x]"


#This carries out a file check, shows the error string if no file is found.
def load_coords_and_data(file_path):
    if not os.path.exists(file_path):
         raise ValueError("File does not exist")

# Loads initial coordinates from file. 
    with open(file_path, "r") as f:
        content_lines = f.read().splitlines()
        start_x, start_y, *move_cmds = content_lines
    
    return int(start_x), int(start_y), move_cmds


def process_and_display_grid(filename):
    x_curr, y_curr, movement_commands = load_coords_and_data(filename)
    grid_instance = GridMap(12, 12)
#Updates the place marker with the current coordinates based on the commands (N,E,S,W).
    grid_instance.place_marker(x_curr, y_curr)

    
    for cmd in movement_commands:
        cleaned_cmd = cmd.strip().upper()

        
        if cleaned_cmd == "N":
            y_curr += 1
        elif cleaned_cmd == "S":
            y_curr -= 1
        elif cleaned_cmd == "E":
            x_curr += 1
        elif cleaned_cmd == "W":
            x_curr -= 1

        print(x_curr, y_curr)
        
        if min(x_curr, y_curr) < 0 or max(x_curr, y_curr) > 12:
            raise ValueError("Movement out of grid bounds")
        
        grid_instance.place_marker(x_curr, y_curr)
    
    grid_instance.show()

#This code controls user input, defining the output.
def main():
    while True:
        user_input = input("Enter filename (or type 'STOP' to exit): ")
        if user_input == "STOP":
            break
        try:
            process_and_display_grid(user_input)
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()