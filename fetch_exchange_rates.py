import requests
import pandas as pd
import os

output_folder = input("Enter output folder path: ")
output_file = os.path.join(output_folder, "exchange_rates.xlsx")

url = "https://api.frankfurter.app/latest?symbols=USD,GBP,INR,PKR"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    rows = []
    for currency, rate in data["rates"].items():
        rows.append({
            "Base": data["base"],
            "Currency": currency,
            "Rate": rate,
            "Date": data["date"]
        })

    df = pd.DataFrame(rows)
    df.to_excel(output_file, sheet_name="Rates", index=False)

    print("exchange_rates.xlsx created successfully.")

else:
    print("Failed to fetch exchange rates from API.")
