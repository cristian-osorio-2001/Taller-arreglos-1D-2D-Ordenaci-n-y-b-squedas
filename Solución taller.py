#Solución Taller Arreglos 1D/2D, ordenaciòn y bùsquedas
#Cristian Jimenez Osorio

#1
def sumatoria_1d(arr):
    total = 0
    for elemento in arr:
        total += elemento
    return total

def probar_sumatoria_1d():
    print(sumatoria_1d([]))
    print(sumatoria_1d([5]))
    print(sumatoria_1d([1, 2, 3]))
    print(sumatoria_1d([-2, 3, -1]))

probar_sumatoria_1d()

#2
def contar_mayores_igual(arr, umbral):
    contador = 0
    for elemento in arr:
        if elemento >= umbral:
            contador += 1
    return contador

def probar_contar_mayores_igual():
    print(contar_mayores_igual([12, 8, 15, 19, 10, 14], 14))
    print(contar_mayores_igual([1, 1, 1], 2))

probar_contar_mayores_igual()

#3
def es_ordenado_asc(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True

print(es_ordenado_asc([]))
print(es_ordenado_asc([3]))
print(es_ordenado_asc([1, 2, 2, 5]))
print(es_ordenado_asc([3, 2, 4]))

#4
def insertar_en_pos(arr, pos, x):
    if pos < 0 or pos > len(arr):
        return None
    nueva = []
    for i in range(len(arr) + 1):
        if i < pos:
            nueva.append(arr[i])
        elif i == pos:
            nueva.append(x)
        else:
            nueva.append(arr[i - 1])
    return nueva

print(insertar_en_pos([10, 20, 30, 40], 2, 25))

#5
def eliminar_en_pos(arr, pos):
    if pos < 0 or pos >= len(arr):
        return arr
    nueva = []
    for i in range(len(arr)):
        if i != pos:
            nueva += [arr[i]]
    return nueva

print(eliminar_en_pos([4,6,8,10,12], 2))

#6
def burbuja(arr):
    n = len(arr)
    nueva = arr[:]
    for i in range(n - 1):
        for j in range(n - i - 1):
            if nueva[j] > nueva[j + 1]:
                nueva[j], nueva[j + 1] = nueva[j + 1], nueva[j]
    return nueva

print(burbuja([5, 3, 8, 3, 1]))

#7
def insercion(arr):
    nueva = arr[:]
    for i in range(1, len(nueva)):
        actual = nueva[i]
        j = i - 1
        while j >= 0 and nueva[j] > actual:
            nueva[j + 1] = nueva[j]
            j -= 1
        nueva[j + 1] = actual
    return nueva

def probar_insercion():
    print(insercion([5, 3, 8, 1, 2]))
    print(insercion([10, 9, 8, 7]))
    print(insercion([1, 2, 3, 4]))
    print(insercion([]))

probar_insercion()


#8
def buscar_lineal(arr, objetivo):
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i
    return -1

print(buscar_lineal([7, 2, 9, 4, 2], 2))
print(buscar_lineal([7, 2, 9, 4, 2], 5))


#9
def buscar_binaria(arr_ordenado, objetivo):
    izquierda = 0
    derecha = len(arr_ordenado) - 1
    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if arr_ordenado[medio] == objetivo:
            return medio
        elif arr_ordenado[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return -1

print(buscar_binaria([1, 2, 4, 5, 9], 5))
print(buscar_binaria([1, 2, 4, 5, 9], 6))


 #10
def suma_total_2d(m):
    total = 0
    for fila in m:
        for valor in fila:
            total += valor
    return total

print(suma_total_2d([[1,2,3],[4,5,6]]))
print(suma_total_2d([[1,2,3],[4,5,6],[7,8,9]]))


#11

def traspuesta(m):
    filas = len(m)
    columnas = len(m[0]) if filas > 0 else 0
    resultado = []
    for j in range(columnas):
        fila_nueva = []
        for i in range(filas):
            fila_nueva.append(m[i][j])
        resultado.append(fila_nueva)
    return resultado

print(traspuesta([[1, 2, 3], [4, 5, 6]]))

#12
def ordenar_y_buscar(arr, objetivo):
    def burbuja(a):
        n = len(a)
        nueva = a[:]
        for i in range(n - 1):
            for j in range(n - i - 1):
                if nueva[j] > nueva[j + 1]:
                    nueva[j], nueva[j + 1] = nueva[j + 1], nueva[j]
        return nueva

    def busqueda_binaria(a, x):
        ini = 0
        fin = len(a) - 1
        while ini <= fin:
            mid = (ini + fin) // 2
            if a[mid] == x:
                return mid
            elif a[mid] < x:
                ini = mid + 1
            else:
                fin = mid - 1
        return -1

    ordenada = burbuja(arr)
    indice = busqueda_binaria(ordenada, objetivo)
    return (ordenada, indice)

print(ordenar_y_buscar([12, 5, 7, 5, 9, 1], 7))