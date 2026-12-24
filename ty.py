# Create a function that accepts an amount of coin until the price of the coke is paid
def main():
    coke_price = 50

    amount_to_be_paid = [5, 10, 25]

    outstanding = 0 - coke_price

    while outstanding < 0:

     pay = int(input(""" How much are you paying:
                    'You can only pay 25, 10  or 5'                   
                   """))
     if pay not in amount_to_be_paid:
        print("Sorry, you can only pay 5, 10 or 25\n")
     else:
        outstanding += pay # Deduct only when pay is 5, 10, 25
        print(f"You have paid {pay}, you have {abs(outstanding)} left\n\n")
    if outstanding == 0:
       print('Coke has been fully paid for. Enjoy!')

main()  