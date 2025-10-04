def fun1(n):
    return n*(n+1)/2
print(fun1(4))
#constant time complexity because in increase in input, the time does not change.
def fun2(n):
    sum = 0
    for i in range(1, n+1):
        sum += i
#time complexity n because when we increase input, the time increases by same value
def fun3(n):
    sum = 0
    for i in range(1, n+1):
        for j in range(i, i+1):
            sum += 1
        return sum
#the time complxity is n*i because the outer loop is running n time and the inner loop is running i times.