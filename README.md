# Study Tracker CLI
A lightweight Python command-line interface (CLI) tool designed to track and log daily study durations. This application utilizes a persistent JSON database to store historical data across multiple sessions.

## Features
Session Accumulation: Allows users to input multiple study sessions per day.
Data Persistence: Automatically saves and updates data in a Study_Tracker.json file.
Input Validation: Ensures only numerical values are processed to maintain data integrity.
Automatic Date Metadata: Uses the system's current date to categorize study logs.

## How It Works
Initialize: The script checks for an existing Study_Tracker.json file.
Input: The user enters study duration in minutes.
Calculate: Entering 0 triggers the final calculation and data update.
Save: The program updates the JSON database with the new accumulated time for the current date.

## Requirements
Python 3.x
No external dependencies required (uses built-in os, json, and datetime libraries).