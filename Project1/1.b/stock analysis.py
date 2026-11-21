# -*- coding: utf-8 -*-
"""
Project 1.2 Exercise: Stock Value by Colour & Currency Conversion
Author: AI Collaborator
"""

import pandas as pd
import requests


def get_aud_exchange_rate():
  """Fetches live exchange rate to convert base currency to AUD."""
  try:
    # Using a reliable free endpoint (ExchangeRate-API)
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
      data = response.json()
      return data["rates"].get(
          "AUD", 1.55
      )  # Default fallback to 1.55 if AUD missing
  except Exception as e:
    print(f"Notice: Could not fetch live exchange rate ({e}). Using fallback.")
  return 1.55  # Safe fallback exchange rate


def analyze_inventory(csv_filename):
  try:
    # Read the CSV file
    df = pd.read_csv(csv_filename)
  except FileNotFoundError:
    print(
        f"Error: Could not find '{csv_filename}'. Make sure it is saved in"
        " this folder!"
    )
    return

  # Clean column names (strip whitespace and convert to lowercase for easy matching)
  df.columns = df.columns.str.strip().str.lower()

  # Identify correct column names dynamically
  try:
    price_col = [c for c in df.columns if "price" in c][0]
    stock_col = [c for c in df.columns if "stock" in c or "qty" in c][0]
    colour_col = [c for c in df.columns if "colour" in c or "color" in c][0]
  except IndexError:
    print("Error: Could not automatically detect Price, Stock, or Colour columns.")
    print("Available columns in your CSV:", list(df.columns))
    return

  # Calculate total value per row (Price x Stock Quantity)
  df["row_total"] = df[price_col] * df[stock_col]

  # Group by colour and sum the total values
  colour_summary = df.groupby(colour_col)["row_total"].sum()

  print("\n" + "=" * 50)
  print(" STOCK VALUE BY COLOUR DASHBOARD")
  print("=" * 50)

  grand_total_base = 0
  for colour, total_value in colour_summary.items():
    print(f"{str(colour).capitalize()}: ${total_value:,.2f}")
    grand_total_base += total_value

  print("-" * 50)
  print(f"Total Combined Stock Value: ${grand_total_base:,.2f}")

  # Bonus: Currency Conversion to AUD
  aud_rate = get_aud_exchange_rate()
  grand_total_aud = grand_total_base * aud_rate

  print(f"\n[BONUS] Currency Conversion (Rate: 1 USD = {aud_rate:.2f} AUD):")
  print(f"Total Stock Value in $AUD: ${grand_total_aud:,.2f}")
  print("=" * 50)


if __name__ == "__main__":
  # Make sure products-10000.csv is in the same directory
  analyze_inventory("products-10000.csv")
