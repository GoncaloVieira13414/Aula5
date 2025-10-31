#dados:

distanciacorrida = int(input("Qual é o comprimento da pista, em km?"))
numerodevoltas = int(input("Quantas voltas houve na competição?"))
condiçoesclimaticas = int(input("1- Bom tempo; 2- Chuvoso"))

#calculos:

distanciatotal = (distanciacorrida * numerodevoltas)

bomferr = round((distanciatotal/3)*2.5,2)
mauferr = round((distanciatotal/2.7)*2.5,2)
bomhonda = round((distanciatotal/3.4)*2.5,2)
mauferr = round((distanciatotal/3)*2.5,2)

if condiçoesclimaticas == 1:

    print()
    print("Obrigado pelas informações, fique com o resultado:","\nDistância total da corrida:",distanciatotal,"\nCusto do combustível total da Ferrari:",bomferr,"€","\nCusto do combustível total da Honda:",bomhonda,"€")

else:

    print()
    print("Obrigado pelas informações, fique com o resultado:", "\nDistância total da corrida:", distanciatotal,"\nCusto do combustível total da Ferrari:", bomferr, "€", "\nCusto do combustível total da Honda:", bomhonda,"€")
