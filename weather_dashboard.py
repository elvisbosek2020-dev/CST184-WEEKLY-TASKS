# -*- coding: utf-8 -*-
"""
Challenge Exercise: Weather Forecast Dashboard
Author: AI Collaborator
"""

from collections import defaultdict
from datetime import datetime
import os
import requests


def fetch_forecast(city_name, api_key):
  """Fetches 5-day / 3-hour forecast data from OpenWeatherMap API."""
  base_url = "https://api.openweathermap.org/data/2.5/forecast"
  params = {"q": city_name, "appid": api_key, "units": "metric"}  # Use Celsius

  try:
    response = requests.get(base_url, params=params)
    if response.status_code == 200:
      return {"success": True, "data": response.json()}
    elif response.status_code == 404:
      return {"success": False, "error": "City not found (404)"}
    elif response.status_code == 401:
      return {"success": False, "error": "Invalid API key (401)"}
    else:
      return {
          "success": False,
          "error": f"API Error: {response.status_code}",
      }
  except requests.exceptions.RequestException as e:
    return {"success": False, "error": f"Connection error: {str(e)}"}


def organize_forecast_data(raw_data):
  """Organizes 3-hour interval data by calendar date."""
  daily_data = defaultdict(list)

  for entry in raw_data.get("list", []):
    # 'dt_txt' format: "2026-06-06 12:00:00"
    dt_str = entry["dt_txt"]
    date_part, time_part = dt_str.split(" ")

    daily_data[date_part].append({
        "time": time_part[:5],  # Keep "HH:MM"
        "temp": entry["main"]["temp"],
        "feels_like": entry["main"]["feels_like"],
        "humidity": entry["main"]["humidity"],
        "description": entry["weather"][0]["description"].capitalize(),
    })

  return daily_data


def process_daily_summaries(daily_data):
  """Computes high/low temperatures and primary conditions for each day."""
  summaries = {}

  for date, entries in daily_data.items():
    temps = [item["temp"] for item in entries]
    condition = entries[len(entries) // 2]["description"]  # Midday condition

    summaries[date] = {
        "high": round(max(temps), 1),
        "low": round(min(temps), 1),
        "condition": condition,
        "entries": entries,
    }

  return summaries


def display_dashboard(city_name, country, summaries):
  """Displays a clean summary for each day."""
  print("\n" + "=" * 50)
  print(f" 5-DAY WEATHER FORECAST DASHBOARD FOR: {city_name.upper()}, {country}")
  print("=" * 50)

  sorted_dates = sorted(summaries.keys())

  for idx, date in enumerate(sorted_dates, start=1):
    data = summaries[date]
    formatted_date = datetime.strptime(date, "%Y-%m-%d").strftime(
        "%A, %b %d, %Y"
    )
    print(f"[{idx}] {formatted_date}")
    print(f"    🌡️  High: {data['high']}°C  |  Low: {data['low']}°C")
    print(f"    ☁️  Condition: {data['condition']}")
    print("-" * 50)

  return sorted_dates


def main():
  print("=== OpenWeatherMap 5-Day Dashboard ===")

  # Option A: Pull from Windows environment variable if set
  api_key = os.environ.get("OPENWEATHERMAP_API_KEY")

  # Option B: Prompt user if environment variable isn't configured
  if not api_key:
    api_key = input(
        "Enter your OpenWeatherMap API key (or press Enter if stored in env): "
    ).strip()

  if not api_key:
    print(
        "Error: An API key is required to fetch weather data. Exiting program."
    )
    return

  city = input("Enter city name: ").strip()
  if not city:
    print("Error: City name cannot be empty.")
    return

  print(f"Fetching forecast data for {city}...")
  result = fetch_forecast(city, api_key)

  if not result["success"]:
    print(f"Failed to fetch data: {result['error']}")
    return

  city_info = result["data"]["city"]
  city_name = city_info["name"]
  country = city_info["country"]

  raw_daily_data = organize_forecast_data(result["data"])
  daily_summaries = process_daily_summaries(raw_daily_data)

  while True:
    sorted_dates = display_dashboard(city_name, country, daily_summaries)

    choice = input(
        "\nEnter the number of the day you want to inspect closely (or 'q'"
        " to quit): "
    ).strip()

    if choice.lower() == "q":
      print("Exiting Weather Dashboard. Have a great day!")
      break

    if choice.isdigit():
      idx = int(choice) - 1
      if 0 <= idx < len(sorted_dates):
        selected_date = sorted_dates[idx]
        formatted_date = datetime.strptime(selected_date, "%Y-%m-%d").strftime(
            "%A, %b %d, %Y"
        )
        details = daily_summaries[selected_date]

        print("\n" + "~" * 50)
        print(f" DETAILED BREAKDOWN FOR: {formatted_date}")
        print("~" * 50)
        print(f"{'Time':<10} | {'Temp (°C)':<10} | {'Humidity':<10} | {'Condition'}")
        print("-" * 50)

        for item in details["entries"]:
          print(
              f"{item['time']:<10} | {item['temp']:<10} |"
              f" {item['humidity']}%{'':<6} | {item['description']}"
          )
        print("~" * 50)

        input("\nPress Enter to return to the main dashboard...")
      else:
        print("Invalid day number selection. Please try again.")
    else:
      print("Invalid input. Please enter a valid number or 'q'.")


if __name__ == "__main__":
  main()
