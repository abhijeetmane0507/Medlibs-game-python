#let begain the code
import time
print("Welcome to the Madlib Game..!!")
print("Please Fill the blanks below")

time.sleep(2)
print("👇")
name = input("Popular hero name:")
verb1= input("Enter verb1:")
verb2= input("Enter verb2:")
verb3= input("Enter verb3:")
verb4= input("Enter verb4:")
adj = input("Adjective:")
number= int(input("Enter single digit number:"))
time.sleep(2)
print("Please wait its loading--!!!")
time.sleep(4)
print("Here we go..!!😎👇")
time.sleep(2)

madlibs=( f""" Hi...!!\n Good to see you...!!\n I am {name}\n i am very good at {verb1}\n One day i was going to Supermart i met Saitama, We both {verb2} ,and laughed..!! Then he challenged 
me to {verb3}\n i was {adj}...!!\n I stood up and accept challenge of {verb3}\nWe fought for {number}hours\n ---And----!!\n At the end Saitama won at {verb4}""")
print(madlibs)