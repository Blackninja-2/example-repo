import math

# Display the menu to the user
print("""
Investment - to calculate the amount of interest you'll earn on your investment.
Bond - to calculate the amount you'll have to pay on a home loan.
""")

# Get user input and convert to lowercase for case-insensitive comparison
choice = input("Enter either 'investment' or 'bond' from the menu above to proceed: ").lower()

# Investment calculation
if choice == "investment":
    print("\n--- Investment Calculator ---")
    
    # Get investment details from user
    try:
        P = float(input("Enter the amount of money you are depositing: "))
        r_percent = float(input("Enter the interest rate (as a percentage, e.g., enter '8' for 8%): "))
        t = int(input("Enter the number of years you plan to invest: "))
        
        # Convert percentage to decimal
        r = r_percent / 100
        
        # Get interest type
        interest_type = input("Enter 'simple' or 'compound' interest: ").lower()
        
        # Calculate based on interest type
        if interest_type == "simple":
            A = P * (1 + r * t)
            print(f"\nWith simple interest, after {t} years at {r_percent}%, you will get back: £{A:,.2f}")
            
        elif interest_type == "compound":
            A = P * math.pow((1 + r), t)
            print(f"\nWith compound interest, after {t} years at {r_percent}%, you will get back: £{A:,.2f}")
            
        else:
            print("Error: Please enter either 'simple' or 'compound' for interest type.")
            
    except ValueError:
        print("Error: Please enter valid numbers for amount, interest rate, and years.")

# Bond calculation
elif choice == "bond":
    print("\n--- Bond Repayment Calculator ---")
    
    # Get bond details from user
    try:
        P = float(input("Enter the present value of the house (e.g., 100000): "))
        annual_interest = float(input("Enter the annual interest rate (e.g., enter '7' for 7%): "))
        n = int(input("Enter the number of months to repay the bond (e.g., 120): "))
        
        # Calculate monthly interest rate
        i = (annual_interest / 100) / 12
        
        # Calculate monthly repayment
        repayment = (i * P) / (1 - math.pow(1 + i, -n))
        
        print(f"\nYour monthly bond repayment will be: £{repayment:,.2f}")
        
    except ValueError:
        print("Error: Please enter valid numbers for house value, interest rate, and months.")

# Invalid input
else:
    print("Error: Please enter either 'investment' or 'bond' to proceed.")

# Example test suggestion
print("\n" + "="*50)
print("Try testing with: 20 years, 8% interest")
print("Simple interest on £1000: £1000 * (1 + 0.08 * 20) = £2600.00")
print("Compound interest on £1000: £1000 * (1 + 0.08)^20 = £4660.96")
print("="*50)