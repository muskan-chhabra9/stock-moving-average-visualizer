import yfinance as yf
import datetime as dt
import matplotlib.pyplot as plt
import sys, os, time
from requests import exceptions

def main():

    available_interval = [{"interval":"1m","meaning":"1 minute"},{"interval":"2m","meaning":"2 minutes"},
        {"interval":"5m","meaning":"5 minutes"},{"interval":"15m","meaning":"15 minutes"},
        {"interval":"30m","meaning":"30 minutes"},{"interval":"60m","meaning":"60 minutes"},
        {"interval":"90m","meaning":"90 minutes"},{"interval":"1h","meaning":"1 hour"},
        {"interval":"1d","meaning":"1 day"},{"interval":"5d","meaning":"5 days"},
        {"interval":"1wk","meaning":"1 week"},{"interval":"1mo","meaning":"1 month"},
        {"interval":"3mo","meaning":"3 months"}]

    intraday = [inter["interval"] for inter in available_interval[0:8]]

    try:
        ticker = input("For what company you would like to examine the moving average?\nPlease provide with the ticker as per Yahoo Finance: ").strip()

        interval = input_interval(available_interval)

        if interval is not None:
            dates = input_dates(interval,intraday)
            window = input_window()

            data = fetch_closing_price(ticker,dates[0],dates[1],interval)

            if data is not None:
                updated_data = calculate_moving_average(data,window,ticker)

                print("Producing the graph...")

                name_file = input_nameFile("Name of the file (with extension, e.g., .png, .jpg):  ")
                style = input_style("Style of the graph: ")

                visualize_stock_trends(ticker,updated_data, window, name_file, style)

                print(f"Graph saved as {name_file}")
            else:
                sys.exit()
        else:
            sys.exit()

    except EOFError:
        sys.exit("\n\n!!Ctrl+D ends the program!!")


def input_interval(interval):

    print("Select one of the below intervals.")

    # Printing the possible intervals
    for inter in interval:
        print(f"{inter["interval"]}-{inter["meaning"]}")

    i = input("Interval of the data: ").strip()

    # If the inputted interval is among the available intervals, the function returns the inputted interval
    if i in [inter["interval"] for inter in interval]:
        return i

    # Otherwise it returns None
    else:
        print("The given interval is not available")
        return None


def input_dates(interval,intraday):

    today = dt.datetime.today().date()

    # Calculating the start date of the last 60 days
    beginning = today-dt.timedelta(days=59)

    while True:

        # If interval is Intraday, then the date can be among last 60 days only
        if interval in intraday:
            print(f"In case of intraday intervals, the date cannot extend beyond last 60 days. It can lie between {beginning} and {today}")

        start_date = is_date("Give the start date for the analysis in yyyy-mm-dd format: ")

        while True:
            input_yn = input(f"Would you like to change the default end date of analysis: {today} (y/n): ").strip().lower()
            if input_yn == "y":
                end_date=is_date("Enter the date in yyyy-mm-dd format: ")
                break
            elif input_yn == "n":
                end_date=today
                break
            else:
                print("Invalid input. Please enter 'y' or 'n'.")
                continue


        if start_date<end_date:
            if interval in intraday:
                if (beginning<=start_date<today) and (beginning<end_date<=today):
                    return start_date,end_date

                # Again prompting the user if the interval is in intraday and the user has not inputted the date among the last 60 days
                continue

            # If interval is not intraday, then return the start and end date
            return start_date,end_date

        # If the start date is greater than end date, then prompt the user again
        print("Give correct start and end dates")
        continue

def input_window():

    while True:
        # Prompts the user for a window or a list of windows
        windows = input("Enter the window size(s) as x, y, z, ... ").strip()

        try:
            windows = windows.split(",")
            # Convert the string to integer
            int_windows = [int(window) for window in windows]
            return int_windows

        except ValueError:
            print("The window is not a number or the input is not in correct format.")
            continue



def fetch_closing_price(ticker, start_date, end_date,interval,max_retries=3):

    for attempt in range(max_retries):
        try:
            data = yf.download(ticker,start=start_date,end=end_date,interval=interval)

            # Extracting only the column containing the closing prices
            prices = data.get("Close")

            # Handling the case where the structure of the data may get changed
            if prices is None:
                print("Yahoo Finance data does not contain 'Close' prices.")
                return None

            if prices.empty:
                print("Invalid Ticker or no data available for the given ticker or no data available for the given date range")
                return None

            return prices

        except exceptions.ConnectionError:
            print("Error: Unable to connect to Yahoo Finance. Please check your internet connection.")
            return None

        except TimeoutError:
            print(f"Attempt {attempt + 1} timed out. Retrying in 2 seconds...")
            time.sleep(2)

    print("Failed to retrieve stock data after multiple attempts.")
    return None


def calculate_moving_average(data, window_size,ticker):

    # Adding one column of moving averages to the data for each window inputted
    for i in window_size:
        temp = data.rolling(window =i).mean()
        data[f"MovingAvg{i}"] = temp.get(ticker)

    return data

def input_nameFile(text):

    while True:
        name = input(text).strip()

        # Handling the case where no file name is given
        if not name:
            print("File name cannot be empty. Please try again.")
            continue

        # Extracting the extension of the file name inputted
        ext = os.path.splitext(name)[1].lower().lstrip(".")

        # Getting the supported extensions for saving the figure
        supported_ext = plt.gcf().canvas.get_supported_filetypes().keys()

        if ext in list(supported_ext):
            return name
        else:
            print(f"The given extension is not supported. Please use one of the following:\n{', '.join(supported_ext)}")
            continue


def input_style(text):
    while True:
        style= input(text)

        # Extracting the available styles for plot in matplotlib.pyplot and adding the default style to the available styles
        available = plt.style.available + ["default"]

        if style in available:
            return style
        else:
            # If the user does not input a style from among the available styles then show all the available styles and reprompting the user
            print(f"{style} style not available. Please use one of the following:\n{', '.join(available)}")
            continue


def visualize_stock_trends(ticker,data,window_size,file_name ,style):

    #Setting the style
    plt.style.use(style)

    # Creating a figure and axes where the size will be 15 rows and 10 columns
    fig,ax= plt.subplots(figsize=(15,10))

    # Extracting the column names of the data
    columns = data.columns.tolist()

    # Plotting a line graph for the closing prices
    data.plot(kind="line", y=columns[0], ax=ax, label=f"Adjusted Closing Prices")

    # Plotting line graphs for each moving average calculated
    for i in range((len(columns)-1)):
        data.plot(kind="line",y=columns[(i+1)],ax=ax, label=f"{window_size[i]} period Moving Average ")

    # Setting the title and xlabel for the axes of the graph
    ax.set(title=f"Simple Moving Average of Closing Prices of {ticker}", xlabel="Time")

    # Saving the figure under the file name inputted by the user
    fig.savefig(file_name)



def is_date(text):
    today = dt.datetime.today().date()
    while True:
        date = input(text).strip()
        try:
            date_obj = dt.datetime.strptime(date, "%Y-%m-%d").date()

            # Handling the case where the user may have inputted a future date
            if date_obj > today:
                print("You cannot enter a future date")
                continue
            return date_obj
        except ValueError:
            print("Invalid date format or non-existent date. Please enter a valid date in yyyy-mm-dd format.")


if __name__ == "__main__":
    main()


