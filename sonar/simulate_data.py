import time
import random
import os

CSV_FILE = "sonar_output.csv"
TEMP_FILE = "sonar_output.tmp"

print("Starting data simulation with scattered points. Press Ctrl+C to stop.")

try:
    while True:
        # Step 1: Write the new set of random points to a temporary file
        with open(TEMP_FILE, 'w') as f:
            f.write("ANGLE\tDISTANCE\n") # Write header

            # Decide how many random objects to generate for this update (e.g., 1 to 5)
            num_points_to_generate = random.randint(1, 5)
            
            # Generate the random data points
            for _ in range(num_points_to_generate):
                # Generate a random angle between 0 and 180 degrees
                random_angle = random.randint(0, 180)
                
                # Generate a random distance between 50cm and 400cm
                random_distance = random.uniform(50, 400)
                
                # Write the scattered point to the file
                f.write(f"{random_angle}\t{random_distance:.2f}\n")

        # Step 2: Atomically rename the temp file to the final filename
        os.replace(TEMP_FILE, CSV_FILE)
        
        print(f"'{CSV_FILE}' updated with {num_points_to_generate} new scattered points.")
        
        # Wait for 2 seconds before generating the next set of points
        time.sleep(2)

except KeyboardInterrupt:
    print("\nSimulation stopped.")
    # Clean up files on exit
    if os.path.exists(CSV_FILE):
        os.remove(CSV_FILE)
    if os.path.exists(TEMP_FILE):
        os.remove(TEMP_FILE)
    print("Cleaned up temporary files.")