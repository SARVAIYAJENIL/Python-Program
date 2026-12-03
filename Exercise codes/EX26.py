# 26.write a program to check wheather a given character is vowel or constant.(if-else)
word = input("enter a word:")
count = 0
for letter in word:
    if letter in "aeiouAEIOU":
        count = count + 1

print("total vowels:", count)
