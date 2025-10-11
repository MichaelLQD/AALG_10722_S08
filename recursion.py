def woo(n):
    if n==0:
        return ""
    else:
        return woo(n-1)+"!"
    
print (woo(5))

def woo3(n, x=0):
    if x == n:
        return ""
    else:
        return woo3(n, x+1)+ "!"

def woo2(n, acc=""):
    if n==0:
        return acc
    else:
        return woo2(n-1, acc+"!")
    
print(woo2(5))
print(woo3(5))