
compradores_forti = []
compradores_ilum = []

def main():
    print ('TOTEM AUTOSERVICIO CONCIERTOS ROCK AND CHILE\n'
    '1.- Comprar entrada a “los Fortificados”.\n'
    '2.- Comprar entrada a “los Iluminados”.\n'
    '3.- Stock de entradas para ambos conciertos.\n'
    '4.- Salir.')
    opcion = input('Ingrese opcion: ')
    while True:
        if opcion == '1':
            compra_entrada_fortificados()
            break
        elif opcion == '2':
            compra_entrada_iluminados()
            break
        elif opcion == '3':
            stock_entradas()
            break
        elif opcion == '4':
            print(compradores_forti)
            print('Programa terminado..')
            break
        else:
            print('Debe ingresar opcion valida!!')
            break


    
def compra_entrada_fortificados():
        while True:
            nombre_forti = input('Ingrese nombre de comprador: ')
            if nombre_forti in compradores_forti:
                print('Ingrese otro nombre')
                break
            else:
                compradores_forti.append(nombre_forti)
                tipo_entrada = input('Ingrese tipo de entrada (G/V): ')
                if tipo_entrada == 'G' or tipo_entrada == 'V':
                    while True:
                        codigo = input('Ingrese codigo de confirmacion: ').strip()
                        codigo_low = codigo.lower()
                        if len(codigo) > 6 and codigo != codigo_low and codigo[-1] == '0' or codigo[-1] == '1' or codigo[-1] == '2' or codigo[-1] == '3' or codigo[-1] == '4' or codigo[-1] == '5' or codigo[-1] == '6' or codigo[-1] == '7' or codigo[-1] == '8' or codigo[-1] == '9':
                            print('Codigo validado.')
                            print('¡Entrada registrada con exito para "Los Fortificados')
                            main()
                            break
                        else:
                            print('Codigo no valido. Intente otra vez')
                else:
                    print('Tipo de entrada ingresada no valida')
            break

 
def compra_entrada_iluminados():
        while True:
            nombre_ilu = input('Ingrese nombre de comprador: ')
            if nombre_ilu in compradores_ilum:
                print('Ingrese otro nombre')
                break
            else:
                compradores_ilum.append(nombre_ilu)
                tipo_entrada = input('Ingrese tipo de entrada (CV/PAL): ')
                if tipo_entrada == 'CV' or tipo_entrada == 'PAL':
                    while True:
                        codigo = input('Ingrese codigo de confirmacion: ').strip()
                        codigo_low = codigo.lower()
                        codigo_upp = codigo.upper()
                        if len(codigo) > 5 and codigo != codigo_low and codigo[0] == codigo_upp[0] and codigo[1] == codigo_upp[1] and codigo[2] == codigo_upp[2] and codigo[-1] == '0' or codigo[-1] == '1' or codigo[-1] == '2' or codigo[-1] == '3' or codigo[-1] == '4' or codigo[-1] == '5' or codigo[-1] == '6' or codigo[-1] == '7' or codigo[-1] == '8' or codigo[-1] == '9':
                            print('Codigo validado.')
                            print('¡Entrada registrada con exito para "Los Iluminados')
                            main()
                            break
                        else:
                            print('Codigo no valido. Intente otra vez')
                else:
                    print('Tipo de entrada ingresada no valida')
            break


def stock_entradas():
    print(f'Entradas disponibles para "Los Fortificados"{500-len(compradores_forti)}')
    print(f'Entradas disponibles para "Los Fortificados"{500-len(compradores_ilum)}')







main()