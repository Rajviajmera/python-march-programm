#Character Input Datetime
import datetime as dt
current_year=dt.datetime.now().year
name=input("enter your name :")
age=int(input("enter your current age :"))
year=current_year - age +100
print("{} you will be 100 year old in the year {}".format(name,year))