x = 10

def display():
    global x
    y = 20

    print("Global variable:", x)
    print("Local variable:", y)

    x = 50

display()

print("Modified global variable:", x)