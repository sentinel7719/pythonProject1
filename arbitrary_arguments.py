# *args     = allows you to pass multiple non-key arguments
# **kwargs  = allows you to pass multiple keyword-arguments
#             * unpacking operator
#             1. positional 2. default 3. keyword 4. ARBITRARY


def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()

    if "apt" in kwargs:
        print(f"{kwargs.get('street')}, "
              f"{kwargs.get('apt')}")
    else:
        print(f"{kwargs.get('street')}")

    print(f"{kwargs.get('city')} "
          f"{kwargs.get('state')}, " 
          f"{kwargs.get('zip')}")



print(shipping_label("Dr.",
                     "Spongebob",
                     "Squarepants",
                     "III",
                     street="123 Fake St",
                     apt="100",
                     city="Detroit",
                     state="MI",
                     zip="54321"
                     ))