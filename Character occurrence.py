word=input("enter a word")
char=input("enter a character")
sum=0
for i in word:
    if i==char:
        sum=sum+1

print(char, "occurred",sum,"times in", word)