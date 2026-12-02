

#logics del programa
Duracion_alta = 180
Clics_alta = 8
Duracion_baja = 60
Clics_bajo = 3

#Datos iniciales
# Forma de la lista de sesiones:[ID del Cliente, Duración de la sesión (en segundos), Número de clics]
Sesiones = [
    ["c0001", 200, 10],
    ["c0002", 150, 5],
    ["c0003", 300, 12],
    ["c0004", 100, 3],
    ["c0005", 250, 2],
    ["c0006", 30, 3]
]

#Modulos : clasificacion de compromiso de cada sesion de usuario
def clasificar_compromiso(Duracion, Clics):
    if Duracion > Duracion_alta and Clics > Clics_alta:
        return "Alto"
    elif Duracion < Duracion_baja or Clics < Clics_bajo:
        return "Bajo"
    else:
        return "Medio"

def Mostrar_informe(Matriz):
    print("=" * 40)
    print("   Informe de compromiso de usuarios")
    print("=" * 40)
    print(f"{'ID del Cliente':>19}{'Compromiso':>15}")
    print("-" * 40)
    for fila in Matriz:
        ID_del_cliente = fila[0]
        Duracion = fila[1]
        Clics = fila[2]
        compromiso = clasificar_compromiso(Duracion,Clics)
        print(f"{ID_del_cliente:>15}{compromiso:>15}")
        print("-" * 40)
if __name__ == "__main__":
    Mostrar_informe(Sesiones)