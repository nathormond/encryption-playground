import math
import sys

def render_golden_spiral(filename):
    # 1. Read the file
    try:
        with open(filename, 'r') as f:
            # Join lines in case the Base64 is split across multiple lines
            data = f.read().replace('\n', '').replace('\r', '').strip()
    except FileNotFoundError:
        print(f"Error: Could not find file '{filename}'")
        return

    if not data:
        print("Error: File is empty.")
        return

    # 2. Configuration
    # Adjust 'scale' to zoom in/out (Try 2.0 to 4.0)
    scale = 0.5 
    
    # Terminal characters are usually taller than they are wide. 
    # 2.0 corrects the aspect ratio so the spiral is circular, not oval.
    aspect_ratio = 2.0 

    # The Golden Angle: 137.508... degrees
    phi = (1 + math.sqrt(5)) / 2
    golden_angle = 2 * math.pi * (1 - 1/phi)

    # 3. Dynamic Canvas Sizing
    # We estimate the radius based on the number of "seeds" (characters)
    max_radius = scale * math.sqrt(len(data))
    
    # Create the grid buffers
    width = int(max_radius * 2 * aspect_ratio) + 4
    height = int(max_radius * 2) + 4
    
    center_x = width // 2
    center_y = height // 2
    
    grid = [[' ' for _ in range(width)] for _ in range(height)]
    
    # 4. Geometric Palette (Light to Dark)
    # These characters replace the Base64 text to make it look like geometry
    palette = " .`:,;~*oO#&@"

    # 5. Plotting the Spiral
    for i, char in enumerate(data):
        # r = c * sqrt(n)
        r = scale * math.sqrt(i)
        theta = i * golden_angle
        
        # Convert Polar to Cartesian (x, y)
        x = int(center_x + (r * math.cos(theta) * aspect_ratio))
        y = int(center_y + (r * math.sin(theta)))
        
        # Check bounds
        if 0 <= y < height and 0 <= x < width:
            # Map the Base64 character to a geometric density shape
            # (Use ord(char) so the visual is mathematically tied to the data)
            val = ord(char)
            shape = palette[val % len(palette)]
            
            grid[y][x] = shape

    # 6. Output to Terminal
    print(f"\n--- Geometric Fingerprint: {filename} ---\n")
    for row in grid:
        # Only print lines that have data to save vertical space
        line_str = "".join(row)
        if line_str.strip():
            print(line_str)
    print("\n-------------------------------------------")

if __name__ == "__main__":
    render_golden_spiral("msg_encoded.txt")
