#include <stdio.h>

// 1. We define the raw Alien Data
// The 'const' ensures it's baked into the read-only section of the binary
const unsigned char alien_data[] = {
    #include "data.h"  // This pulls in your formatted hex numbers
};

int main() {
    int total_bits = 1679;     // Length of the Arecibo message
    int width = 23;            // The "Prime Number" width
    int col = 0;

    printf("\n--- INCOMING TRANSMISSION ---\n\n");

    // Loop through every byte in the array
    for (int i = 0; i < sizeof(alien_data); i++) {
        unsigned char byte = alien_data[i];

        // Loop through the 8 bits in each byte (High bit to Low bit)
        for (int bit = 7; bit >= 0; bit--) {
            
            // Stop if we hit the end of the actual message (ignore padding)
            if ((i * 8 + (7 - bit)) >= total_bits) break;

            // Check if the bit is 1 or 0
            if ((byte >> bit) & 1) {
                printf("##"); // 1 = Pixel
            } else {
                printf("  "); // 0 = Space
            }

            // Handle the line wrapping (Every 23 pixels)
            col++;
            if (col == width) {
                printf("\n");
                col = 0;
            }
        }
    }

    printf("\n--- END OF TRANSMISSION ---\n");
    return 0;
}
