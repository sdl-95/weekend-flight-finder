from datetime import date, timedelta


def get_weekends(n=8):
    today = date.today()

    days_until_friday = (4 - today.weekday()) % 7   #monday is represented by 0, friday by 4

    #If today is Friday, the previous calculation returns zero.
    # However, we decided not to search flights departing on the current day.
    # Therefore, we move to the following Friday, seven days later:
    if days_until_friday == 0:
        days_until_friday = 7

    first_friday = today + timedelta(days=days_until_friday)

    weekends = []

    for i in range(n):
        departure = first_friday + timedelta(weeks=i)   #the departure is every friday
        returning = departure + timedelta(days=2)       #the returning flight is on sunday

        weekends.append((departure.isoformat(), returning.isoformat())) #we convert dates into strings

    return weekends #list of size 8 (we call the flight API 8 times, one call for the next 8 weekends)


if __name__ == "__main__":
    print(get_weekends())