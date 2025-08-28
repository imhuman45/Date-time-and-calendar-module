from datetime import date , time , datetime

today = date.today()
now = datetime.now()
print("\nToday is: ", today)
print("\nCurrent date and time is: ", now)
print("|n Date components are: " , today.year , today.month , today.day)