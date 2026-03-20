import serial
import joblib
import pandas as pd
import time

# 1. SETUP
PORT = 'COM4' # <--- IMPORTANT: Change this to your actual COM port
BAUD = 9600

try:
    # Load your trained ML brain
    model = joblib.load('radar_brain.pkl')
    print("AI Brain Loaded Successfully!")
    
    # Open connection to Arduino
    ser = serial.Serial(PORT, BAUD, timeout=1)
    time.sleep(2) # Wait for Arduino to reset
    print(f"Connected to {PORT}. Start waving objects!")
except Exception as e:
    print(f"Error: {e}")
    exit()

try:
    while True:
        if ser.in_waiting > 0:
            # Read line from Arduino (the 129,15. format)
            line = ser.read_until(b'.').decode('utf-8').strip().replace('.', '')
            
            if ',' in line:
                try:
                    angle, dist = map(float, line.split(','))
                    
                    # 2. THE PREDICTION
                    # We put the data into a DataFrame to match how we trained it
                    input_data = pd.DataFrame([[angle, dist]], columns=['angle', 'distance'])
                    prediction = model.predict(input_data)[0]
                    
                    # 3. PRINT RESULTS
                    print(f"Angle: {int(angle):>3}° | Dist: {int(dist):>2}cm | Object: {prediction}")
                    
                except ValueError:
                    continue # Skip messy lines

except KeyboardInterrupt:
    print("\nStopping Live Radar...")
    ser.close()