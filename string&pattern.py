
# Reverse a String
a = "hello"
b = a[::-1]
print(b)

# Output:
olleh



# Check if a given string is a palindrome
a = input("enter a string: ")
if a == a[::-1]:
    print("palindrome")
else:
    print("not palindrome")

# Output:
enter a string: racecar  
palindrome

enter a string: python  
not palindrome



# Count number of vowels and consonants in a string
n = input("enter a string: ")
vowels_count = 0
consonants_count = 0
vowels = "AEIOUaeiou"
for i in n:
    if i in vowels:
        vowels_count += 1
    elif i.isalpha():
        consonants_count += 1
print("vowels_count:", vowels_count)
print("consonants_count:", consonants_count)

# Output:
enter a string: hello world  
vowels_count: 3  
consonants_count: 7



# Remove spaces from a given string
a = input("enter a string: ")
b = a.replace(" ", "")
print(b)

# Output:
enter a string: hello world  
helloworld




# Count the frequency of each character in a string
a = input("enter a string: ")
freq = {}
for char in a:
    freq[char] = freq.get(char, 0) + 1
print("character frequencies:")
for char, count in freq.items():
    print(char, ":", count)

# Output:
enter a string: hello  
character frequencies:  
h : 1  
e : 1  
l : 2  
o : 1

