# Visualize Moving Averages on Closing Prices
#### Video Demo:
## Description

This project is a stock market analysis tool that fetches historical stock price data from Yahoo Finance and visualizes moving averages of closing prices. The user can select the stock ticker, time interval, and moving average window(s) to generate a graphical representation of stock trends. The tool is designed for traders, investors, and analysts looking for insights into stock price movements.

## Features

- Fetches historical stock data using Yahoo Finance (`yfinance` package)
- Allows the user to select different time intervals (e.g., 1m, 1d, 1mo)
- Supports multiple moving average windows (e.g., 10-day, 50-day, 200-day)
- Handles errors like incorrect ticker symbols and missing data
- Customizable graph styles for better visualization
- Saves generated graphs as image files

## Technologies Used

- Python
- `yfinance` for stock data retrieval
- `matplotlib` for data visualization
- `requests` for handling HTTP requests
- `datetime` for managing date inputs

## Installation

### Prerequisites

Ensure you have Python installed on your system.

### Install Dependencies

Use the following command to install the required dependencies:

```sh
pip install -r requirements.txt
```

## Usage

Run the script using the following command:

```sh
python project.py
```

The script will prompt you for:

1. A stock ticker symbol (e.g., AAPL for Apple Inc.)
2. A time interval for analysis
3. A date range for fetching stock prices
4. One or more moving average window sizes
5. A filename to save the generated graph
6. A graph style for visualization

The program will then fetch the stock data, compute moving averages, and generate a graph showing stock trends.

## Example Output

If you choose **AAPL**, an interval of **1d**, start & end dates and window of **10, 50, and 200 days**, the output graph will display the stock's closing prices along with the selected moving averages.

## Testing

This project includes unit tests using `unittest.mock`. To run the tests, execute:

```sh
pytest test_project.py
```

This will verify that input functions and data fetching work as expected.

## Limitations & Future Improvements

- Currently, the project supports only simple moving averages (SMA). Future versions could include exponential moving averages (EMA) or other technical indicators.
- Limited to Yahoo Finance data, which may have availability constraints for some tickers or intervals.

### Author: Muskan Chhabra
