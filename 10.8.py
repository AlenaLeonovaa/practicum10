from datetime import datetime


def format_date_time(date_string):
    """
        Parses a date string in MM/DD/YYYY HH:MM:SS format
        and prints it in DD.MM.YY 12h format with AM/PM.
        """
    try:
        dt_obj = datetime.strptime(date_string, "%m/%d/%Y %H:%M:%S")
        formatted = dt_obj.strftime("%d.%m.%y %I:%M:%S %p")
        print(formatted)

    except ValueError:
        print("Ошибка: Введена неверная дата или неверный формат.")


if __name__ == "__main__":
    format_date_time("10/25/2023 14:30:05")
    format_date_time("122/04/1990 13:12:12")