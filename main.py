gross = float(input("Enter gross salary: "))
    children = int(input("Enter number of children: "))

    # Determine base tax rate
    if gross < 1000:
        tax_rate = 0.10
    elif gross < 2000:
        tax_rate = 0.12
    elif gross < 4000:
        tax_rate = 0.14
    else:
        tax_rate = 0.18

    # Tax reduction per child
    if gross < 2000:
        tax_rate -= children * 0.01
    else:
        tax_rate -= children * 0.005

    # Ensure tax rate is not negative
    if tax_rate < 0:
        tax_rate = 0

    # Calculate net salary
    net = gross * (1 - tax_rate)

    print("Net salary:", net)