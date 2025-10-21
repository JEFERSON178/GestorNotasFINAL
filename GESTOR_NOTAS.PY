# gestor_notas.py
# Gestor de Notas Académicas - Consola
# Autor: Jeferson
# Fecha entrega: 24/10/2025


# Estructura de datos principal:
# cursos -> lista de diccionarios: {"nombre": str, "nota": float}
# historial -> pila (lista) con strings describiendo cambios
# cola_revisiones -> lista (se usa como cola para simulación)

def mostrar_menu():
    print("\n====== GESTOR DE NOTAS ACADÉMICAS ======")
    print("1. Registrar nuevo curso")
    print("2. Mostrar todos los cursos y notas")
    print("3. Calcular promedio general")
    print("4. Contar cursos aprobados y reprobados")
    print("5. Buscar curso por nombre (búsqueda lineal)")
    print("6. Actualizar nota de un curso")
    print("7. Eliminar un curso")
    print("8. Ordenar cursos por nota (ordenamiento burbuja)")
    print("9. Ordenar cursos por nombre (ordenamiento inserción)")
    print("10. Buscar curso por nombre (búsqueda binaria)")
    print("11. Simular cola de solicitudes de revisión")
    print("12. Mostrar historial de cambios (pila)")
    print("13. Salir")
    opcion = input("Seleccione una opción: ")
    return opcion.strip()

# ---------- Validaciones ----------
def validar_nombre(nombre):
    if nombre is None:
        return False
    return nombre.strip() != ""

def validar_nota(nota_str):
    try:
        n = float(nota_str)
        if 0 <= n <= 100:
            return True, n
        else:
            return False, None
    except:
        return False, None

# ---------- Funciones principales ----------
def registrar_curso(cursos):
    nombre = input("Ingrese el nombre del curso: ").strip()
    if not validar_nombre(nombre):
        print("Nombre no válido. No puede estar vacío.")
        return
    nota_str = input("Ingrese la nota obtenida (0-100): ").strip()
    ok, nota = validar_nota(nota_str)
    if not ok:
        print("Nota no válida. Debe ser un número entre 0 y 100.")
        return
    cursos.append({"nombre": nombre, "nota": nota})
    print("Curso registrado con éxito.")

def mostrar_cursos(cursos):
    if not cursos:
        print("No hay cursos registrados.")
        return
    print("Cursos registrados:")
    for i, c in enumerate(cursos, start=1):
        print(f"{i}. {c['nombre']} - Nota: {c['nota']}")

def calcular_promedio(cursos):
    if not cursos:
        print("No hay cursos para calcular el promedio.")
        return
    suma = sum(c["nota"] for c in cursos)
    prom = suma / len(cursos)
    print(f"Promedio general: {prom:.2f}")

def contar_aprobados_reprobados(cursos):
    aprobados = sum(1 for c in cursos if c["nota"] >= 60)
    reprobados = len(cursos) - aprobados
    print(f"Cursos aprobados: {aprobados}")
    print(f"Cursos reprobados: {reprobados}")

# Búsqueda lineal (permite coincidencia parcial, case-insensitive)
def busqueda_lineal(cursos, termino):
    termino = termino.lower()
    resultados = []
    for c in cursos:
        if termino in c["nombre"].lower():
            resultados.append(c)
    return resultados

def buscar_curso_lineal_ui(cursos):
    termino = input("Ingrese el nombre del curso: ").strip()
    if not validar_nombre(termino):
        print("Término no válido.")
        return
    encontrados = busqueda_lineal(cursos, termino)
    if not encontrados:
        print("No se encontró ningún curso con ese término.")
    else:
        for c in encontrados:
            print(f"Curso encontrado: {c['nombre']} - Nota: {c['nota']}")

# Actualizar nota
def actualizar_nota(cursos, historial):
    nombre = input("Ingrese el nombre del curso: ").strip()
    if not validar_nombre(nombre):
        print("Nombre no válido.")
        return
    # buscar coincidencia exacta ignorando mayúsculas (primera coincidencia)
    idx = next((i for i,c in enumerate(cursos) if c["nombre"].lower() == nombre.lower()), None)
    if idx is None:
        print("Curso no encontrado (busca por nombre exacto, sin distinguir mayúsculas).")
        return
    actual = cursos[idx]["nota"]
    nueva_str = input("Ingrese la nueva nota (0-100): ").strip()
    ok, nueva = validar_nota(nueva_str)
    if not ok:
        print("Nota no válida.")
        return
    cursos[idx]["nota"] = nueva
    historial.append(f"Se actualizó: {cursos[idx]['nombre']} - Nota anterior: {actual} → Nueva nota: {nueva}")
    print("Nota actualizada correctamente.")

# Eliminar curso
def eliminar_curso(cursos, historial):
    nombre = input("Ingrese el curso a eliminar: ").strip()
    if not validar_nombre(nombre):
        print("Nombre no válido.")
        return
    idx = next((i for i,c in enumerate(cursos) if c["nombre"].lower() == nombre.lower()), None)
    if idx is None:
        print("Curso no encontrado.")
        return
    confirm = input("¿Está seguro que desea eliminarlo? (s/n): ").strip().lower()
    if confirm == 's':
        eliminado = cursos.pop(idx)
        historial.append(f"Se eliminó: {eliminado['nombre']} - Nota: {eliminado['nota']}")
        print("Curso eliminado correctamente.")
    else:
        print("Operación cancelada.")

# Ordenamiento burbuja por nota (descendente)
def ordenar_por_nota_burbuja(cursos):
    n = len(cursos)
    # hacemos copia para no modificar el orden original a menos que se desee
    arr = cursos[:]  # copia superficial de diccionarios
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j]["nota"] < arr[j+1]["nota"]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    print("Cursos ordenados por nota (descendente):")
    for i,c in enumerate(arr, start=1):
        print(f"{i}. {c['nombre']} - Nota: {c['nota']}")
    return arr

# Ordenamiento por inserción por nombre (alfabético ascendente)
def ordenar_por_nombre_insercion(cursos):
    arr = cursos[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j]["nombre"].lower() > key["nombre"].lower():
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    print("Cursos ordenados por nombre (A-Z):")
    for i,c in enumerate(arr, start=1):
        print(f"{i}. {c['nombre']} - Nota: {c['nota']}")
    return arr

# Búsqueda binaria por nombre (requiere lista ordenada por nombre asc)
def busqueda_binaria_por_nombre(cursos_ordenados, termino):
    termino = termino.lower()
    low = 0
    high = len(cursos_ordenados) - 1
    while low <= high:
        mid = (low + high) // 2
        nombre_mid = cursos_ordenados[mid]["nombre"].lower()
        if nombre_mid == termino:
            return cursos_ordenados[mid]
        elif nombre_mid < termino:
            low = mid + 1
        else:
            high = mid - 1
    return None

def buscar_curso_binario_ui(cursos):
    if not cursos:
        print("No hay cursos registrados.")
        return
    # Se advierte que debe estar ordenado por nombre
    print("Para usar búsqueda binaria, los cursos deben estar ordenados por nombre (A-Z).")
    ordenar_confirm = input("¿Desea ordenar ahora por nombre antes de buscar? (s/n): ").strip().lower()
    if ordenar_confirm == 's':
        cursos_ordenados = ordenar_por_nombre_insercion(cursos)
    else:
        cursos_ordenados = cursos[:]
    termino = input("Ingrese el nombre del curso a buscar (nombre exacto): ").strip()
    if not validar_nombre(termino):
        print("Término no válido.")
        return
    resultado = busqueda_binaria_por_nombre(cursos_ordenados, termino)
    if resultado:
        print(f"Curso encontrado: {resultado['nombre']} - Nota: {resultado['nota']}")
    else:
        print("Curso no encontrado (búsqueda binaria requiere coincidencia exacta del nombre).")

# Simular cola de solicitudes de revisión
def simular_cola_revisiones():
    print("Ingrese curso para revisión (escriba 'fin' para terminar):")
    cola = []
    while True:
        nombre = input("> ").strip()
        if nombre.lower() == 'fin':
            break
        if validar_nombre(nombre):
            cola.append(nombre)
        else:
            print("Nombre no válido. Intente de nuevo.")
    if not cola:
        print("No se ingresaron solicitudes.")
        return
    print("\nProcesando solicitudes:")
    while cola:
        curso = cola.pop(0)  # desencolar
        print(f"Revisando: {curso}")

# Mostrar historial (pila)
def mostrar_historial(historial):
    if not historial:
        print("No hay cambios registrados en el historial.")
        return
    print("Historial de cambios recientes:")
    for i, evento in enumerate(reversed(historial), start=1):  # mostrar en orden inverso (LIFO)
        print(f"{i}. {evento}")

# Función principal
def main():
    cursos = []
    historial = []  # pila de eventos (strings)
    while True:
        opcion = mostrar_menu()
        if opcion == '1':
            registrar_curso(cursos)
        elif opcion == '2':
            mostrar_cursos(cursos)
        elif opcion == '3':
            calcular_promedio(cursos)
        elif opcion == '4':
            contar_aprobados_reprobados(cursos)
        elif opcion == '5':
            buscar_curso_lineal_ui(cursos)
        elif opcion == '6':
            actualizar_nota(cursos, historial)
        elif opcion == '7':
            eliminar_curso(cursos, historial)
        elif opcion == '8':
            ordenar_por_nota_burbuja(cursos)
        elif opcion == '9':
            ordenar_por_nombre_insercion(cursos)
        elif opcion == '10':
            buscar_curso_binario_ui(cursos)
        elif opcion == '11':
            simular_cola_revisiones()
        elif opcion == '12':
            mostrar_historial(historial)
        elif opcion == '13':
            print("Gracias por usar el Gestor de Notas Académicas. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()
