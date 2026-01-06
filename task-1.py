# dimond share pattern
#solution

import string 

def pattern(n):
    for i in range(0,n+1):
        print(" "*(n-i),end=" ")
        for j in range(i):
            print(chr(65+j)+"",end = " ")
        print()
    for i in range(n-1,0,-1):
        print(" "*(n-i),end=" ")
        for j in range(i):
            print(chr(65+j)+"",end=" ")
        print()

n = int(input("Enter number "))
pattern(n)
