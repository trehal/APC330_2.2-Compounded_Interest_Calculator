'''
Trevon Hall
Programing 1: Lesson 2.1
February 14th, 2025
'''

import math

#Program Introduction
print("This program calculated the compounded amount for an investment earning compound interest.")

#Get User Input and Store in a Variable
user_principal = float(input("Enter the Principal amount: "))
interest_rate = float(input("Enter the Interest Rate: "))
compound_rate = float(input("Enter the amount of Times per year Interest is Compounded: "))
investment_years = int(input("Enter the Total Number of Years on the Investment: "))

#Calculate the Compounded Amount
compounded_amount = user_principal * math.pow(1 + interest_rate / compound_rate, compound_rate * investment_years)

#Output the Compounted Amount
print("The compounded amount after " + str(investment_years) + " years is $" + str(round(compounded_amount, 2)))