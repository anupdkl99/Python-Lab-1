def check_duplicate(numbers):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                return True

    return False

numbers = [1, 2, 3, 4, 2]

if check_duplicate(numbers):
    print("Duplicates found")
else:
    print("No duplicates")