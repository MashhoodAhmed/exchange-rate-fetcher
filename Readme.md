# Exchange Rate Fetcher (Python)

A Python script that fetches the latest currency exchange rates from a public API and exports them to an Excel file.

The script retrieves real-time exchange rates for selected currencies and saves the data in a structured Excel format for easy analysis and reporting.

## Features
- Fetches live exchange rates from an external API
- Supports multiple currencies
- Exports data to an Excel file
- Simple and interactive command-line usage
- Graceful handling of API errors

## Data Source
Exchange rates are retrieved from the **Frankfurter API**:
https://www.frankfurter.app/


## Requirements
- Python 3.x

## Installation
Clone the repository:
git clone https://github.com/your-username/exchange-rate-fetcher.git

cd exchange-rate-fetcher

## Install dependencies:
pip install -r requirements.txt

## Usage

Run the script using Python:
python fetch_exchange_rates.py

When prompted, enter the folder path where the Excel file should be saved

Enter output folder path: C:\Users\YourName\Reports

## Output
The script generates an Excel file named:


exchange_rates.xlsx

Excel Columns

Base – Base currency

Currency – Target currency

Rate – Exchange rate

Date – Rate date

## Example

USD
GBP
INR
PKR
(All rates are relative to the base currency returned by the API.)