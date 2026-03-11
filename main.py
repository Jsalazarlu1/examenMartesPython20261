import random

# --- 1. ESTRUCTURA DE DATOS ---
usuarios_servicio = []

def inicializar_datos():
    """Crea los 10 registros iniciales requeridos."""
    # Limpiamos la lista por si se corre varias veces
    usuarios_servicio.clear() 
    
    nombres = ["Juan", "Maria", "Pedro", "Ana", "Luis", "Elena", "Carlos", "Sofia", "Diego", "Paula"]
    
    for i in range(1, 11):
        # Generar 30 consumos (1 mes)
        consumos_mes = [random.randint(10, 100) for _ in range(30)]
        
        usuario = {
            "id": i,
            "nombre": nombres[i-1],
            "documento": random.randint(101000000, 1099999999),
            "estrato": random.randint(1, 6),
            "consumoEnergetico": consumos_mes,
            "estado": "ACTIVO",
            "correo": f"user{i}@mail.com",
            "password": f"pass{i}"
        }
        usuarios_servicio.append(usuario)

# --- 2. MÓDULO DE AUTENTICACIÓN ---
def login():
    intentos = 3
    print("\n" + "="*30)
    print("      SISTEMA DE GESTIÓN")
    print("="*30)
    
    while intentos > 0:
        correo = input("Correo: ")
        clave = input("Contraseña: ")
        
        exito = False
        for u in usuarios_servicio:
            if u["correo"] == correo and u["password"] == clave:
                exito = True
                break
        
        if exito:
            print("\n>>> Login exitoso. Bienvenido.")
            return True
        else:
            intentos -= 1
            if intentos > 0:
                print(f"Credenciales incorrectas. Intentos restantes: {intentos}")
            else:
                print("\nCUENTA BLOQUEADA TEMPORALMENTE.")
                return False

# --- 3. GESTIÓN Y ORDENAMIENTO (VERSIÓN COMPLETA) ---
def mostrar_y_ordenar_usuarios():
    """Calcula el consumo total y muestra la tabla completa con todos los campos."""
    
    # Creamos una lista temporal para procesar los datos con su total acumulado
    resumen_completo = []
    
    for u in usuarios_servicio:
        # ACUMULADOR MANUAL (Para demostrar la lógica al profesor)
        total_kwh = 0
        for valor in u["consumoEnergetico"]:
            total_kwh += valor
            
        resumen_completo.append({
            "id": u["id"],
            "nombre": u["nombre"],
            "documento": u["documento"],
            "estrato": u["estrato"],
            "total": total_kwh,
            "estado": u["estado"]
        })
    
    # MÉTODO DE LISTA: SORT (Ordena por la clave 'total')
    resumen_completo.sort(key=lambda x: x["total"])
    
    # --- CABECERA DE LA TABLA ---
    print("\n" + "="*85)
    print(f"{'ID':<4} | {'NOMBRE':<12} | {'DOCUMENTO':<12} | {'ESTRATO':<8} | {'ESTADO':<10} | {'TOTAL KWH'}")
    print("="*85)
    
    # --- FILAS DE LA TABLA ---
    for r in resumen_completo:
        print(f"{r['id']:<4} | {r['nombre']:<12} | {r['documento']:<12} | {r['estrato']:<8} | {r['estado']:<10} | {r['total']} KWH")
    
    print("="*85)
    print(f"Total de registros procesados: {len(resumen_completo)}")

# --- 4. MENÚ PRINCIPAL ---
def menu():
    inicializar_datos() # Se ejecuta en segundo plano, sin mensajes molestos
    
    if login():
        while True:
            print("\n----------- MENÚ -----------")
            print("1. Gestionar usuarios ")
            print("2. Salir")
            opcion = input("Seleccione: ")
            
            if opcion == "1":
                mostrar_y_ordenar_usuarios()
            elif opcion == "2":
                print("Cerrando sistema...")
                break
            else:
                print("Opción inválida.")

if __name__ == "__main__":
    menu()