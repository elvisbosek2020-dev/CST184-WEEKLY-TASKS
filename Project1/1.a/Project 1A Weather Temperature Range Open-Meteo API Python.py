"""Project 1A: Weather Temperature Range

Course: Scripting, Automation, and IoT
Description: Fetches the last 30 days of daily minimum and maximum temperatures 
from the Open-Meteo API, displays the last 7 days in a 3-column format 
(Min, Max, Range), and identifies the days with the smallest and largest ranges.
"""

from datetime import datetime
import requests


def main():
  # Set coordinates (Defaulting to Melbourne, Australia - update if required)
  LAT, LON = -37.8136, 144.9631

  # API endpoint for Open-Meteo historical weather data
  url = "https://api.open-meteo.com/v1/forecast"
  params = {
      "latitude": LAT,
      "longitude": LON,
      "daily": ["temperature_2m_min", "temperature_2m_max"],
      "past_days": 30,
      "forecast_days": 0,
      "timezone": "auto",
  }

  print("Fetching weather data from Open-Meteo API...")
  response = requests.get(url, params=params)
  response.raise_for_status()
  daily = response.json()["daily"]

  # Process records into a clean list of dictionaries
  records = []
  for date, t_min, t_max in zip(
      daily["time"], daily["temperature_2m_min"], daily["temperature_2m_max"]
  ):
    t_range = round(t_max - t_min, 1)
    records.append(
        {"date": date, "min": t_min, "max": t_max, "range": t_range}
    )

  # Display the last 7 days in the required 3-column format
  print("\n--- Last 7 Days Weather Temperature Range ---")
  print(f"{'Min (°C)':<10} {'Max (°C)':<10} {'Range (°C)':<10}")
  print("-" * 32)
  for day in records[-7:]:
    print(f"{day['min']:<10.1f} {day['max']:<10.1f} {day['range']:<10.1f}")

  # Bonus: Find the day with the smallest and largest range in the past 30 days
  smallest = min(records, key=lambda x: x["range"])
  largest = max(records, key=lambda x: x["range"])

  print("\n--- Bonus: 30-Day Extremes ---")
  print(
      f"Smallest Range: {smallest['date']} with"
      f" {smallest['range']:.1f}°C (Min: {smallest['min']}°C,"
      f" Max: {smallest['max']}°C)"
  )
  print(
      f"Largest Range:  {largest['date']} with"
      f" {largest['range']:.1f}°C (Min: {largest['min']}°C,"
      f" Max: {largest['max']}°C)"
  )


if __name__ == "__main__":
  main()
