frase = input("Ingrese una frase: ")
letra = input("Ingrese una letra: ")

flower = frase.lower()
llower = letra.lower()
count=0
for f in flower:
    if(llower == f):
        count += 1
    else:
        count = count
print(f"El número de veces que aparece la letra {llower} es: {count}")