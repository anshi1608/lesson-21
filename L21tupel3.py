#Write a program to check whether the given tuple - (1,2,3,3,2,1) is a palindrome or not. If it's a palindrome, then it is the same after being reversed.
r = (1, 2, 3, 3, 2, 1)

def palindrome(r):
    e = len(r) - 1
    s=0
    while s<e:
        if r[s] != r[e]:
            return False
        s=s+1
        e=e-1
    return True

if (palindrome(r)):
    print("tupel is a palindrome")
else:
    print("tupel is not a palindrome")