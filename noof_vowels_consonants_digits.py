s= input("Enter a sentence:")
vowels=0
digits=0
consonants=0
for ch in s:
    if ch.lower() in 'aeiou':
        vowels+=1
    elif ch.isdigit():
        digits+=1
    elif ch.isalpha():
        consonants=consonants+1
print("Number of vowels:", vowels)
print("Number of consonants:",consonants)
print("Number of digits:", digits)
