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