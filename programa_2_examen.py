#2. -Escriba un programa contenga una función llamada curvi(letra_mayuscula).
#Curvi recibe una letra mayúscula y devuelve 0 si la letra no contiene curvas
#y 1 si las contiene. Porejemplo A no contiene curvas pero B si las contiene.
#Incluya la letra Ñ. Si la letra esminúscula devuelve siempre 0.
#b. Utilice esta función para determinar el número de letras curvis que contiene una palabra.
#c. Sustituya dichas letras por asteriscos

def curvis(letra):
    curvis="QRUOPSGJÑBCD"
    respuesta=0
    if(letra in curvis):
        respuesta=1
    return(respuesta)

def programa_2():
   palabra=raw_input("Dime una palabra, en mayúsculas: ")
   suma=0
   cont=0
   longitud=len(palabra)
   for letra in palabra:
       curvis(letra)
       
   print("La palabra "+palabra+" tiene "+str(suma)+" curvis")
   for cont in range(0,longitud):
       suma=suma+curvis(palabra(cont))
       if(curvis(palabra(cont))==1):
           palabra(cont)='

programa_2()
