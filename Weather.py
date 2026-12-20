import datetime
import calendar 
city = input("Enter your city name :")
temp = float(input("Enter today's temperature in C:"))
if temp > 35:
    print("Warning: It is very hot today !")
if temp > 25 :
    print("Great day to go outside!")
else: 
    print("Grab a jacket before you go out!")
if temp > 35:
    print("Weather : Sorching hot")
elif temp > 25 :
    print("Weather : Warm and sunny")
elif temp > 15:  
    print("Weather : Cool and breezy")
else:
    print("Weather: Cold - Stay warm")    
now = datetime.datetime.now()
print("City:" , city)
print("Time now:" , now)
print(calendar.calendar(now.year))        