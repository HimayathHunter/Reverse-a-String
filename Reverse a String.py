string = str(input("Please enter your own string value:"))
string2=('')
for i in string:
    string2=i+string2

print("\nThe Original string value=", string)
print("\nThe reversed string=", string2)