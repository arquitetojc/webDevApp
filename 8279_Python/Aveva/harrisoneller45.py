# ============================================================
# Pulling Data From AVEVA PI With Python
# AVEVA PI and The PI Web API
# From: Harrison Eller, posted 17/JAN/2026
#
# URL: https://medium.com/@harrisoneller45/pulling-data-from-aveva-pi-with-python-45aa467ac9f6
# Accessed: 27/NOV/2026
# ============================================================

import requests
import json

# Configuration
base_url = "https://your-server/piwebapi"  # Replace with your PI Web API endpoint
username = "your_username"  # Replace with your credentials
password = "your_password"
point_webid = "your_point_webid"  # WebID of the PI point (e.g., for a gas turbine sensor)
output_file = "pi_data_output.txt"

# Construct the URL for recorded (historical) data
# Parameters: startTime=*-7d (last 7 days), endTime=* (now), maxCount=150000 (limit results), boundaryType=Inside
url = f"{base_url}/streams/{point_webid}/recorded?startTime=*-7d&endTime=*&boundaryType=Inside&maxCount=150000"

# Make the GET request with Basic Auth
response = requests.get(url, auth=(username, password), verify=False)  # Set verify=True in production

# Check for success
if response.status_code != 200:
    print(f"Error: {response.status_code} - {response.text}")
    exit()

# Parse JSON response
data = response.json()

# Extract timestamps, values, and quality
timestamps = []
values = []
qualities = []

for item in data.get("Items", []):
    timestamps.append(item.get("Timestamp"))
    values.append(item.get("Value"))
    qualities.append(item.get("Good"))  # True/False for data quality

# Zip data for easy handling
events = zip(timestamps, values, qualities)

# Write to file
with open(output_file, "w") as f:
    for event in events:
        f.write(f"Timestamp: {event[0]}, Value: {event[1]}, Good: {event[2]}\n")

print(f"Data written to {output_file}")

