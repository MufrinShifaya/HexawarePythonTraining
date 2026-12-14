
def linear_search(a, target):
    for i in range(len(a)):
        if a[i] == target:
            return i

    return -1


a = [10, 20, 30, 40, 50]

target = int(input("Enter the element to search: "))

result = linear_search(a, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
