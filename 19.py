text = input("Enter a string: ")
sub = input("Enter substring: ")

for i in range(len(text)):
    if text[i:i + len(sub)] == sub:
        print("Substring found at index:", i)
        break
else:
    print("Substring not found")