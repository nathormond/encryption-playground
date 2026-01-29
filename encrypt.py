import math
import os
import sys

def encrypt_spiral(input_file="msg_encoded.txt", output_file="art_output.txt"):
    if not os.path.exists(input_file):
        print(f"Error: '{input_file}' not found.")
        return

    with open(input_file, 'r') as f:
        data = f.read().replace('\n', '').replace('\r', '').strip()

    # --- CONFIGURATION ---
    # 1.5 is roughly the minimum safe scale to prevent data loss
    scale = 1.0          
    aspect_ratio = 2.0   
    # ---------------------

    # Setup Canvas
    max_radius = scale * math.sqrt(len(data))
    width = int(max_radius * 2 * aspect_ratio) + 6
    height = int(max_radius * 2) + 6
    
    center_x = width // 2
    center_y = height // 2
    
    # Initialize grid with None to detect collisions
    grid = [[None for _ in range(width)] for _ in range(height)]
    
    phi = (1 + math.sqrt(5)) / 2
    golden_angle = 2 * math.pi * (1 - 1/phi)

    # Plot Data
    for i, char in enumerate(data):
        r = scale * math.sqrt(i)
        theta = i * golden_angle
        
        x = int(center_x + (r * math.cos(theta) * aspect_ratio))
        y = int(center_y + (r * math.sin(theta)))
        
        if 0 <= y < height and 0 <= x < width:
            if grid[y][x] is not None:
                print(f"\n[FATAL ERROR] Collision detected at index {i}.")
                print(f"Scale {scale} is too small. Characters are overwriting each other.")
                print("Try increasing scale to 1.6 or 2.0.")
                sys.exit(1) # Stop immediately to prevent bad data
            grid[y][x] = char

    # Write to file
    with open(output_file, "w") as out:
        for row in grid:
            # Convert None back to space
            line = "".join([c if c is not None else ' ' for c in row])
            out.write(line + "\n")

    print(f"Success! Encoded art saved to '{output_file}' with Scale {scale}.")

if __name__ == "__main__":
    encrypt_spiral()
