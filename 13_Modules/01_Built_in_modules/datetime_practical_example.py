from datetime import date
dob = date(2002,5,10)
today = date.today()
age = today.year - dob.year
if (today.month,today.day) < (dob.month,dob.day):
  age-=1
print("Age:",age)