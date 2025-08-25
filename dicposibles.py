#En la lista se coloca la lista de cada caracter parte del alfabeto
alf=[0,1]
dic=[]
for y in range(0,2):
    for z in range(0,2):
        for w in range(0,2):
            palabra="%s%s%s"%(alf[w],alf[y],alf[z])
            print(palabra)
            dic.append(palabra)
            #Mediante 2 iteraciones se crean todas las combinaciones de 3 caracteres
print(dic)
