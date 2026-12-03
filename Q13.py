text = input("Enter a string: ")
ch = input("Enter one character: ")
if text.startswith(ch) and text.endswith(ch):
    print("String starts and ends with", ch)
else:
    print("Condition not satisfied")
