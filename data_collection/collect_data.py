import serial
import csv
import time

# Change 'COM3' to your Arduino port
ser = serial.Serial('COM3', 9600)
label = input("What object are you scanning? (e.g. cup/empty): ")
filename = f"datasets/{label}_data.csv"

print(f"Starting scan for {label}. Move the object around...")

with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["angle", "distance", "label"])
    
    count = 0
    try:
        while count < 500: # Collect 500 data points
            if ser.in_waiting > 0:
                line = ser.read_until(b'.').decode('utf-8').replace('.', '')
                if ',' in line:
                    angle, dist = line.split(',')
                    writer.writerow([angle, dist, label])
                    count += 1
                    if count % 50 == 0: print(f"Progress: {count}/500")
    except KeyboardInterrupt:
        print("Saving and exiting...")

print(f"Done! Data saved to {filename}")