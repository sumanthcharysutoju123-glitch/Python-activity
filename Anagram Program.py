# Anagram Program

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

s1 = sorted(str1.lower())
s2 = sorted(str2.lower())

if s1 == s2:
    print("Anagram")
else:
    print("Not Anagram")