import os
import json
from datetime import datetime

# --- CONFIGURATION & DATABASE ---
# Setup persistent storage and current timestamp
file_name = "Study_Tracker.json"
current_date = datetime.now().strftime("%B %d, %Y")
total_duration = 0

# Check if database exists; load existing data or initialize an empty dictionary
if os.path.exists(file_name):
    with open(file_name, "r") as file:
        database = json.load(file)
else:
    database = {}

# --- INPUT & ACCUMULATION LOGIC ---
# Collect study sessions in minutes
while True:
    duration_input = input('Enter your study duration in minutes (or "0" to finish and calculate): ')
     # Sentinel value to exit the loop
    if duration_input == '0':
        break
    # Input validation: Ensure only integers are processed
    if duration_input.isdigit():
        total_duration += int(duration_input)
    else:
        print("Please enter a valid number!")

# --- DATABASE UPDATE ---
# If date exists, increment the duration; otherwise, create a new entry
if current_date in database:
    database[current_date] += total_duration
else:
    database[current_date] = total_duration

# --- DATA PERSISTENCE ---
# Write the updated database back to the JSON file
with open(file_name, 'w') as file:
    json.dump(database, file, indent=4)

# Display final summary for the day
print(f'Total Duration {current_date}: {total_duration} minutes')
        


