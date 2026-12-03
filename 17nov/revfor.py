n = int(input("enter limit "))
for i in range(1,n+1) :
    if(i%2==0):
        for j in range(n,0,-1):
            print(j,end=" ")
        n = n -1
        for x in range(1,i+1):
            print(end=" ")
        print()
    else:
        for k in range(1,n+1):
            print(k,end=" ")
        n-=1
        for x in range(1,i+1):
             print(end=" ")
        print()
