import math
import os

def decrypt_spiral(input_file="art_output.txt"):
    if not os.path.exists(input_file):
        print(f"Error: '{input_file}' not found.")
        return

    with open(input_file, 'r') as f:
        # Read lines, preserving whitespace
        lines = f.readlines()
        grid = [line.replace('\n', '').replace('\r', '') for line in lines]

    # --- CONFIGURATION (Must match Encryptor) ---
    scale = 1.0 
    aspect_ratio = 2.0
    # --------------------------------------------

    height = len(grid)
    width = len(grid[0]) if height > 0 else 0
    center_x = width // 2
    center_y = height // 2

    phi = (1 + math.sqrt(5)) / 2
    golden_angle = 2 * math.pi * (1 - 1/phi)

    decoded_chars = []
    
    i = 0
    consecutive_empty = 0
    
    # Extraction Loop
    while True:
        r = scale * math.sqrt(i)
        theta = i * golden_angle
        
        x = int(center_x + (r * math.cos(theta) * aspect_ratio))
        y = int(center_y + (r * math.sin(theta)))
        
        if y < 0 or y >= height or x < 0:
            break 
        
        if x >= len(grid[y]):
            char = ' '
        else:
            char = grid[y][x]

        if char == ' ':
            consecutive_empty += 1
            if consecutive_empty > 10: break
        else:
            decoded_chars.append(char)
            consecutive_empty = 0
        i += 1

    result = "".join(decoded_chars)
    
    # Save to file
    with open("msg_decoded.txt", "w") as f:
        f.write(result)
    print(f"Decoded data saved to 'msg_decoded.txt'.")

if __name__ == "__main__":
    decrypt_spiral()
