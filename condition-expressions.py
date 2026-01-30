# Conditional expression = A one-line shortcut for the if-else statement (ternary operator)
#                           Print or assign one of two values based on a condition
#                           X if condition else Y

user_role = "guest"

access_level = "Full Access" if user_role == "admin" else "Limited Access"

print(access_level)
