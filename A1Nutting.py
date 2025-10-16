#Robert Nutting
#Calculating how much money is left over at the end of the month and bills are paid

#Input
#in this group a series of questions will be asked to gather data on
#how much money you make and how much you spend on bills.
while True:
    print('Greetins, lets make a budget. Please answer questions to two places after decimal')
    name = input('What is your name? ')
    pay = float (input('How much do you make an hour? '))
    week1 = float (input('How many hours did you work in week 1? '))
    week2 = float (input('How many hours did you work in week 2? '))
    week3 = float (input('How many hours did you work in week 3? '))
    week4 = float (input('How many hours did you work in week 4? '))
    rent = float (input('How much is your rent? '))
    utilities = float (input('How much are your utilities? '))
    ride = float (input('How much is your transportation? '))
    food = float( input('How much spent on food? '))
 #the cost of your car is a fixed rate
    CAR = 357.75

#Process
#this is all the formulas that are going to be computed to figure out how much you have left
    hours = week1 + week2 + week3 + week4
    income = pay * hours
    expenses = rent + utilities + ride + food + CAR
    Left = income - expenses

#output
#this is where all the infomarion get printer out for your viewing
#along with the results of the computations
    print('Budget report for', name)
    print()
    print (f'{"Item":20s}{"Amount ($)":15s}')
    print (f'{"Car":20s}{CAR:.2f}')
    print (f'{"Rent":20s}{rent:.2f}')
    print (f'{"Utilities":20s}{utilities:.2f}')
    print (f'{"Transportation":20s}{ride:.2f}')
    print (f'{"Food":20s}{food:.2f}')
    print()
    print (f'{"Total Income":20s}{income:.2f}')
    print (f'{"Total Expenses":20s}{expenses:.2f}')
    print (f'{"Leftover":20s}{Left:.2f}')

#Repeat
#this gives you the options to do a new one or exit.
    restart_report = input('Would you like to do a new budget? (y/n): ')
    if restart_report == 'n':
        print("Thank you, have a great day.")
        break
