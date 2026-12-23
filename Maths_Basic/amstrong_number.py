'''
N=371
3^3+7^3+1^3=371
'''
def amstrong_number(n:int):
    original=n
    sum1=0
    while(n>0):
        last_digit=n%10
        n=n//10
        sum1+=last_digit**3
    if sum1==original:
        return "Amstrong_number"
    return "Not-a-Amstrong_number"
print(amstrong_number(371))