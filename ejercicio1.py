#muestra la suma de los numeros pares entre 0 y un numero indicado por el usuario. use una funcion recursiva
#sumaPares(6) = 12

#01,2,3,4,5,6

#2+4+6=12
def sumaPares(n,x=1,suma=0):
    if x==n+1:
        return suma
    else:
        if x%2==0:
            return sumaPares(n,x+1,suma+x)
        else:
            return sumaPares(n,x+1,suma)
        
print(sumaPares(7))