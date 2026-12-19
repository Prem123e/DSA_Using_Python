#second largest element
def second_largest(arr,n):
    largest=arr[0]
    slargest=-1
    for num in arr:
        if num> largest:
            slargest=largest
            largest=num
        elif num < largest and num>slargest:
            slargest=num
    return slargest
#second smallest
def second_smallest(arr,n):
    smallest = float('inf')
    ssmallest = float('inf')
    for num in arr:
        if num<smallest:
            ssmallest=smallest
            smallest=num
        elif num!=smallest and num<ssmallest:
            ssmallest=num
    return ssmallest
arr=[1,2,3,4,5]
n=len(arr)
print(second_largest(arr,n))
print(second_smallest(arr,n))