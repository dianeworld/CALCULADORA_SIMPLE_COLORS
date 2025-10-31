# Codis de colors ANSI
ROIG = '\033[91m'
VERD = '\033[92m'
GROC = '\033[93m'
BLAU = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
RESET = '\033[0m'

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return None
    return a / b

def potencia(a, b):
    return a ** b

def main():
    print(f'{CYAN}Calculadora simple amb colors{RESET}\n')

    # Demanar números i validar entrada
    try:
        x = float(input(f'{GROC}Introdueix el primer número: {RESET}'))
        y = float(input(f'{GROC}Introdueix el segon número: {RESET}'))
    except ValueError:
        print(f'{ROIG}Error: Has d\'introduir un número vàlid.{RESET}')
        return

    while True:
        print(f'\n{MAGENTA}Operacions disponibles:{RESET}')
        print(f'{BLAU}1.{RESET} Sumar')
        print(f'{BLAU}2.{RESET} Restar')
        print(f'{BLAU}3.{RESET} Multiplicar')
        print(f'{BLAU}4.{RESET} Dividir')
        print(f'{BLAU}5.{RESET} Potència')
        print(f'{BLAU}q.{RESET} Sortir')

        opcion = input(f'{GROC}Tria una opció (1/2/3/4/5) o q per sortir: {RESET}')

        if opcion.lower() == 'q':
            print(f'{CYAN}Adéu!{RESET}')
            break
        elif opcion == '1':
            print(f'{VERD}El resultat de la suma és: {sumar(x, y):.2f}{RESET}')
        elif opcion == '2':
            print(f'{VERD}El resultat de la resta és: {restar(x, y):.2f}{RESET}')
        elif opcion == '3':
            print(f'{VERD}El resultat de la multiplicació és: {multiplicar(x, y):.2f}{RESET}')
        elif opcion == '4':
            resultat = dividir(x, y)
            if resultat is None:
                print(f'{ROIG}Error: divisió entre zero{RESET}')
            else:
                print(f'{VERD}El resultat de la divisió és: {resultat:.2f}{RESET}')
        elif opcion == '5':
            print(f'{VERD}El resultat de la potència és: {potencia(x, y):.2f}{RESET}')
        else:
            print(f'{ROIG}Opció no vàlida. Torna-ho a provar.{RESET}')

if __name__ == "__main__":
    main()
