from project import input_interval, input_style, is_date, input_nameFile, fetch_closing_price, input_window
from unittest.mock import patch
import datetime as dt


def test_input_interval():

    available_interval = [{"interval":"1m","meaning":"1 minute"},{"interval":"2m","meaning":"2 minutes"},
        {"interval":"5m","meaning":"5 minutes"},{"interval":"15m","meaning":"15 minutes"},
        {"interval":"30m","meaning":"30 minutes"},{"interval":"60m","meaning":"60 minutes"},
        {"interval":"90m","meaning":"90 minutes"},{"interval":"1h","meaning":"1 hour"},
        {"interval":"1d","meaning":"1 day"},{"interval":"5d","meaning":"5 days"},
        {"interval":"1wk","meaning":"1 week"},{"interval":"1mo","meaning":"1 month"},
        {"interval":"3mo","meaning":"3 months"}]

    # Correct input
    with patch("builtins.input") as mock_input:
        mock_input.return_value = "1m"
        assert input_interval(available_interval)=="1m"

    # Correct input but with space before and after
    with patch("builtins.input") as mock_input:
        mock_input.return_value=" 1mo "
        assert input_interval(available_interval)=="1mo"

    # Correct input
    with patch("builtins.input") as mock_input:
        mock_input.return_value="1 month"
        assert input_interval(available_interval)==None

    # Correct input but with space in between
    with patch("builtins.input") as mock_input:
        mock_input.return_value="1 mo"
        assert input_interval(available_interval)==None

    # Wrong input
    with patch("builtins.input") as mock_input:
        mock_input.return_value="25m"
        assert input_interval(available_interval)==None


def test_input_style():
    text="Style: "

    # correct style inputted
    with patch("builtins.input") as mock_input:
        mock_input.return_value = "ggplot"
        assert input_style(text)=="ggplot"

    # First input-wrong style, second input-valid tyle
    with patch("builtins.input") as mock_input:
        mock_input.side_effect=["hello","ggplot"]
        assert input_style(text) == "ggplot"

    # correct style
    with patch("builtins.input") as mock_input:
        mock_input.return_value = "default"
        assert input_style(text) == "default"

def convert(date):
    # Converting the date to particular format
    return dt.datetime.strptime(date, "%Y-%m-%d").date()

def test_is_date():
    text="Date: "

    # Correct date in correct format
    with patch("builtins.input") as mock_input:
        mock_input.return_value = "2024-01-01"
        assert is_date(text) == convert("2024-01-01")

    # First input - wrong format, second input - correct format
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["01-01-2024","2024-01-01"]
        assert is_date(text) == convert("2024-01-01")

    # First input- invalid day, second input-valid day
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["2024-01-40","2024-01-04"]
        assert is_date(text) == convert("2024-01-04")

    # First input- invalid month, second input- valid month
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["2024-21-40","2024-12-04"]
        assert is_date(text) == convert("2024-12-04")

    # First input- future date, second input - correct date
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["2025-03-31", "2025-02-02"]
        assert is_date(text) == convert("2025-02-02")


def test_input_nameFile():
    text="File Name: "

    # correct input
    with patch("builtins.input") as mock_input:
        mock_input.return_value = "name.jpg"
        assert input_nameFile(text) == "name.jpg"

    # First input- no extension, second input- correct file name
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["name","name.jpg"]
        assert input_nameFile(text) == "name.jpg"

    # first input- unavailable extension, second input- correct file name
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["name.gif","name.jpg"]
        assert input_nameFile(text) == "name.jpg"

def test_fetch_closing_price():

    # Wrong ticker
    assert fetch_closing_price("Muskan",convert("2015-01-01"),convert("2025-01-01"),"1d") == None


def test_input_window():

    # Windows are numbers and are inputted in correct format
    with patch("builtins.input") as mock_input:
        mock_input.return_value = "10, 100, 200, 300"
        assert input_window() == [10,100,200,300]

    # No space after commas
    with patch("builtins.input") as mock_input:
        mock_input.return_value = "10,100,200,300"
        assert input_window() == [10,100,200,300]

    # First input- no comma (wrong format), second input- correct input
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["10 100 200 300","10, 100, 200, 300"]
        assert input_window() == [10,100,200,300]

    # any number of windows
    with patch("builtins.input") as mock_input:
        mock_input.return_value = "10, 100, 200"
        assert input_window() == [10,100,200]

    # first input- windows in text , second input - windows in numbers
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["ten, hundred, two hundred, three hundred","10, 100, 200, 300"]
        assert input_window() == [10,100,200,300]
