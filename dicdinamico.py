#Se define una funcion donde se hace la creación de todas las posibles combinaciones de 2 listas
def sumas(uno,dic):
    dicc=[]
    for x in range(0,len(uno)):
        for y in range(0,len(dic)):
            palabra=uno[x]+dic[y]
            dicc.append(palabra)
    return dicc        
#Se define el alfabeto con todos los caracteres que lo componen
alf=["a","b","c","d"]
print(alf[0]+alf[1])
dic=[]
#El usuario ingresa la cantidad de caracteres que tendran las combinaciones
cant=int(input("Dame la cantidad"))
if cant==1:
    print(alf)
else:
    for x in range(0,len(alf)):
        for y in range(0,len(alf)):
            dic.append(alf[x]+alf[y])
    for xy in range(0,cant-2):
        dic=sumas(alf,dic)

    print(dic)

