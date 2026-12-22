import datetime, random as rn
import webbrowser as wb
import countVowels
import sys
print("Todays date is",datetime.date.today())
# wb.open("Google Chrome.lnk")
name = input("Enter your name: ")
print("number of vowels are ",countVowels.countvowels(name))
sys.exit()
print('Random number is',rn.randint(1,15))