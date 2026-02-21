import phonenumbers 
from phonenumbers import timezone,geocoder,carrier
#timezone tell us about the area wher this phone number is. and geocoder is for finding the service of the sim.
#carrier is releted to the sim. like which type phone number is.
number=input("Enter your number with +__ :")
phone =phonenumbers.parse(number)#parse provide the details of rhe phone number.
time=timezone.time_zones_for_number(phone)
cari=carrier.name_for_number(phone,"en")#en for show name in the english.
reg=geocoder.description_for_number(phone,"en")
print(phone)
print(time)
print(cari)
print(reg)