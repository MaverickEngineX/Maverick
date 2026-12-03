age = int(input("Enter your age: "))
has_account = input("Do you have an active account? True/False: ") == "True"

if age< 18:
    print("Access denied")

elif age >= 18:
    if has_account:
        print("Access granted")
    else:
        print("Account required")