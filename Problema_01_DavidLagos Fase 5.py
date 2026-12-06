
def clasificar_compromiso(duracion_segundos, numero_clics):
    """
    Calcula la clasificación de compromiso de una sesión según su duración y clics.
    - Alto: duración > 180 s y clics > 8
    - Bajo: duración < 60 s o clics < 3
    - Medio: cualquier otro caso
    """
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe_compromiso(matriz_sesiones):
   
    print("============================================================")
    print("       INFORME DE NIVEL DE COMPROMISO DE CLIENTES           ")
    print("============================================================")
    print(f"{'ID Cliente':<15} {'Duración (s)':<15} {'Clics':<10} {'Compromiso'}")
    print("-" * 60)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {duracion:<15} {clics:<10} {nivel}")

    print("============================================================")


def main():
    sesiones_clientes = [
        ["CLI-001", 240, 12], #Compromiso Alto 
        ["CLI-002", 45, 5],    
        ["CLI-003", 150, 6],   
        ["CLI-004", 210, 2],   
        ["CLI-005", 185, 9],   
        ["CLI-006", 120, 4],   
    ]

    generar_informe_compromiso(sesiones_clientes)

if __name__ == "__main__":
    main()
