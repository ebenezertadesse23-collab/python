sentence = input("Enter a sentence: ").lower()
alphabet = ("qwertyuiopasdfghjklzxcvbnm")
is_panagram = True
for i in alphabet:
    if i not in sentence:
        is_panagram = True
        break
if is_panagram:
    print("Pangram")
else:
    print("Not a Pangram")
