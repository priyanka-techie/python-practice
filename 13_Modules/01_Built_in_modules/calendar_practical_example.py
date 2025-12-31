import calendar
year = 2025
month = 6
cal = calendar.monthcalendar(year,month)
working_days = sum(1 for week in cal for day in week[:5] if day != 0)
print("Working days:",working_days)