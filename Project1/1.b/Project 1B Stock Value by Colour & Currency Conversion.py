"""Project 1B: Stock Value Calculator

Course: Scripting, Automation, and IoT
Description: Reads stock inventory data from a Campus Online CSV file, calculates 
the total value (Price x Quantity) per colour, sums the total inventory value, 
and converts the results into $AUD using an open exchange rate API.
"""

import csv
import requests

# Configuration file and column mappings (adjust to match your campus file)
FILENAME = "stock_data.csv"
COLOUR_COL = "Colour"
PRICE_COL = "Price"
QTY_COL = "Stock Quantity"


def main():
  colour_totals = {}

  # Read and process the stock inventory file
  try:
    with open(FILENAME, mode="r", encoding="utf-8-sig") as f:
      reader = csv.DictReader(f)
      for row in reader:
        colour = row[COLOUR_COL].strip()
        # Clean currency symbols or commas if present in the price string
        price = float(row[PRICE_COL].replace("$", "").replace(",", ""))
        qty = int(row[QTY_COL])

        stock_value = price * qty
        colour_totals[colour] = colour_totals.get(colour, 0.0) + stock_value
  except FileNotFoundError:
    print(
        f"Error: Could not find '{FILENAME}'. Please ensure it is in the same"
        " directory."
    )
    return

  total_stock_usd = sum(colour_totals.values())

  # Display base stock value (USD)
  print("--- Stock Value by Colour (USD) ---")
  for colour, val in colour_totals.items():
    print(f"{colour}: ${val:,.2f}")
  print(f"\nTotal Stock Value (USD): ${total_stock_usd:,.2f}")

  # Bonus: Fetch USD to AUD conversion rate from Frankfurter API
  try:
    rate_res = requests.get("https://api.frankfurter.app/latest?from=USD&to=AUD")
    rate_res.raise_for_status()
    usd_to_aud = rate_res.json()["rates"]["AUD"]

    print(f"\n--- Bonus: Stock Value in $AUD (Exchange Rate: {usd_to_aud}) ---")
    for colour, val in colour_totals.items():
      print(f"{colour}: ${val * usd_to_aud:,.2f} AUD")
    print(f"\nTotal Stock Value ($AUD): ${total_stock_usd * usd_to_aud:,.2f} AUD")
  except Exception as e:
    print(
        "\nCould not fetch exchange rate for AUD bonus:",
        e,
    )


if __name__ == "__main__":
  main()
