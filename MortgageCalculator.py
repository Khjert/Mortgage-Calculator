#Establishing input variables

loan_amount = float(input("What's the total amount needing to be borrowed?: "))
interest_rate = float(input("What's the interest rate?: "))
loan_length = float(input("How many years will the length of the loan be?: "))

# Converting inputs for use in the mortgage calculation formula

monthly_interest_rate = interest_rate / 100 / 12
number_of_payments = loan_length * 12


# Formula for mortgage payment calculator
# M = P [ r(1+r)^n ] / [ (1+r)^n - 1]
# M = Monthly Payment
# P = Principal
# r = Interest Rate
# n = Number of Payments

monthly_payment = loan_amount * (monthly_interest_rate * (1 + monthly_interest_rate) ** number_of_payments) / ((1 + monthly_interest_rate) ** number_of_payments - 1)

# Returning print statements with info for the user
print(f"You're monthly payment will be ${monthly_payment:.2f}")
total_paid = monthly_payment * number_of_payments
print(f"You're total amount paid will be ${total_paid:.2f}")
total_interest_paid = total_paid - loan_amount
print(f"By the end of your loan you will have paid ${total_interest_paid:.2f} in interest.")