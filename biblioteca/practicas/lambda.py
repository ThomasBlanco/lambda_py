#1.Primer paso: Crear la variable lambda
Par = lambda Num: Num % 2 == 0    
print(Par(4))
    
    
    
    
    
    
#Zona dde funciones
 
def calcular_par(Num):
    if Num % 2 == 0:
        return f"{Num} es un número par"
   
#Codigo principal
par=calcular_par(4)
print(par)

lista_numeros = [1, 2, 3, 4, 5, 6]
lista_par = list(map(calcular_par(n), lista_numeros))
