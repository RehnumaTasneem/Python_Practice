
word = input("Enter a word: ")

print("Letters of the word:")
for ch in word:
    print(ch)

reversed_word = word[::-1]
print("Reversed word:", reversed_word)
