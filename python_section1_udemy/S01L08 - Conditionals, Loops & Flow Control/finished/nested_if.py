age = 20
has_ticket = True

if age >= 18:
    print("Age check passed")
    if has_ticket:
        print("Welcome in")
    else:
        print("Please buy a ticket")
else:
    print("Adults only")
