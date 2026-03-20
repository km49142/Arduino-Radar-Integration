import pandas as pd
import glob
import os
import re

def clean_value(val):
    # This uses a Regular Expression to keep only numbers and decimals
    if isinstance(val, str):
        # Find all numbers (including decimals) and join them
        numbers = re.findall(r"[-+]?\d*\.\d+|\d+", val)
        return float(numbers[0]) if numbers else None
    return val

# Path to your datasets
path = 'datasets'
all_files = glob.glob(os.path.join(path, "*.csv"))

print(f"Found {len(all_files)} files to clean...")

for filename in all_files:
    # Read the file
    df = pd.read_csv(filename)
    
    # Apply the cleaner to the 'angle' and 'distance' columns
    df['angle'] = df['angle'].apply(clean_value)
    df['distance'] = df['distance'].apply(clean_value)
    
    # Remove any rows that ended up empty/broken
    df = df.dropna()
    
    # Overwrite the old file with the clean version
    df.to_csv(filename, index=False)
    print(f"Cleaned {filename}")

print("\nAll data is now numeric! You can run train_model.py now.")