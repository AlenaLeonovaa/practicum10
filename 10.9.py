from datetime import datetime


def seconds_since_year(date_string):
    """
       Calculates the number of seconds elapsed from the beginning
       of the year (January 1st, 00:00:00) to the given date.
       """
    try:
        current_dt = datetime.strptime(date_string, "%m/%d/%Y %H:%M:%S")
        year_start = datetime(current_dt.year, 1, 1, 0, 0, 0)

        result = current_dt - year_start
        return int(result.total_seconds())

    except ValueError:
        return "Ошибка: Неверный формат даты"


if __name__ == "__main__":
    print(seconds_since_year(input()))
