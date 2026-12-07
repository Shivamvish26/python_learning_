password = "Maple#Tree7"

specials = "!@#$%^&*()-_+="
has_upper = False
has_lower = False
has_digit = False
has_special = False

for ch in password:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    elif ch in specials:
        has_special = True

long_enough = len(password) >= 8

checks = {
    "At least 8 characters": long_enough,
    "Has an uppercase letter": has_upper,
    "Has a lowercase letter": has_lower,
    "Has a digit": has_digit,
    "Has a special character": has_special,
}

score = 0
print(f"Password: {password}")
for label, passed in checks.items():
    if passed:
        score += 1
        print(f"  [x] {label}")
    else:
        print(f"  [ ] {label}")

if score == 5:
    rating = "Strong"
elif score >= 3:
    rating = "Medium"
else:
    rating = "Weak"

print(f"Score: {score} / 5")
print(f"Rating: {rating}")
