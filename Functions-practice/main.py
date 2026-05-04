def evenorodd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
    
print(evenorodd(10))

def max_number(num1 , num2):
    if num1 > num2:
        return num1
    return num2

print(max_number(4, 9))

def count_vowels(name):
    vowels = "aeiouAEIOU"
    count = 0
    for char in name:
        if char in vowels:
            count += 1
    return count
    
print(count_vowels("Jacky"))

def password_strength(password):
    if len(password) < 6:
        return "Weak"
    
    has_letter = any(char.isalpha() for char in password)
    has_number = any(char.isdigit() for char in password)
    
    if has_letter and has_number:
        return "Strong"
    elif has_letter:
        return "Medium"
    else:
        return "Weak"