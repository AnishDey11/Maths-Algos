# PASSWORD

s=input("Enter password: ")
n=int(input("Enter number of instructions: "))
s=list(s)
for i in range(n):
    l,r,k=map(int,input().split())
    for j in range(l,r+1):
        if s[j].islower():
            s[j]=chr((ord(s[j])-97+k)%26+97)
        elif s[j].isupper():
            s[j]=chr((ord(s[j])-65+k)%26+65)
print("Encrypted password:",''.join(s))
