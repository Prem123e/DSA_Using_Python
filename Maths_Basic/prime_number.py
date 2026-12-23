def prime_numbres(n):
    cnt=0
    for i in range(1,n+1):
        if n%i==0:
            cnt+=1
    if cnt==2:
        return "prime-number"
    else:
        return "composite"
print(prime_numbres(11))