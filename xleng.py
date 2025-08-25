#Se importa sys para poder terminar la ejecución
import sys
def funcion(x,val):
#Esta funcion se encarga de comprobar si una cadena esta dentro de una lista
    for uv in range(0,len(x)):
        if val==str(x[uv]):
           #print("sigue")
           valido=True
           return
        else:
            uy=0
    print("Valor invalido")
    sys.exit(0)

x=[0,2,4,6,8]
y=["%s%s"% (x[1], x[0]),"%s%s"% (x[2], x[0]),"%s%s"% (x[3], x[0]),"%s%s"% (x[4], x[0])] 
#Se arma la lista con las posibles combinaciones contempladas
print(y)
valido=False
val=str(input())
for xx in range(0,len(val)):
    valor=val[xx]
    funcion(x,valor)
#Para comprobar si la cadena es valida, se evalua primero si los caracteres lo son, si los caracteres no son validos la cadena tampoco lo es
print("Caracteres validos")
funcion(y,val)
print("Cadena valida")

