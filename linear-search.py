items = ["Florida", "Georgia", "Delaware", "Alabama", "California"]

def linear_search(arr, target):
    target_lower = target.lower()
    for i in range(len(arr)):
        if arr[i].lower() == target_lower:
            return i
    return -1

state_to_find = input("Enter the state to find: ")
position = linear_search(items, state_to_find)

if position != -1:
    print(f"Item found at position {position}")
else:
    print("Item not found")