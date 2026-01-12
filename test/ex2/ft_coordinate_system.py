import sys
import math


def return_val(x1, y1, z1, x2, y2, z2):
    return math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)


def calculate_distance(pos):
    rslt = return_val(0, 0, 0, pos[0], pos[1], pos[2])
    print(f"Distance between (0, 0, 0) and {pos}: {rslt:.2f}\n")


if __name__ == "__main__":
    sign = False
    print("=== Game Coordinate System ===\n")
    size = len(sys.argv)
    if size == 2:
        pos1 = (10, 20, 5)
        lst = sys.argv[1].split(",")
        i = 0
        list_arr = []
        while i < 3:
            try:
                list_arr.append(int(lst[i]))
            except ValueError as tmp:
                if sign is False:
                    error_msg = tmp
                sign = True
            i += 1
        print("Position created:", pos1)
        calculate_distance(pos1)
        if sign is False:
            pos2 = tuple(list_arr)
            print(f"Parsing coordinates: \"{sys.argv[1]}\"")
            print(f"Parsed position: {pos2}")
            calculate_distance(pos2)
            print("Unpacking demonstration:")
            print(f"Player ar x={pos2[0]}, y={pos2[1]}, z={pos2[2]}")
            print(f"Player ar X={pos2[0]}, Y={pos2[1]}, Z={pos2[2]}")
        else:
            print(f"Parsing invalid coordinates: \"{sys.argv[1]}\"")
            print("Error parsing coordinates:", error_msg)
            print("Error details - Type: ValueError, Args: (\"{error_msg}\")")
