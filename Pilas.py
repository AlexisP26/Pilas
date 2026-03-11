#la mejor manera de entenderlo es con ctrl z y ctrl y
#que sacan siempre el ultimo objeto
#metodos push() insertar
# -pop() elimina y devuelve el último elemento de la pila
# -peek() muestra el último elemento de la pila sin eliminarlo.
#isEmpty() verifica si la pila está vacía.
#isFull() verifica si la pila está llena.
class concesionario:

    def __init__(self, productos):
        self.productos = productos

    def productos_disponibles(self):
        productos_disponibles = []

        for i in range(len(self.productos)):
            matriz_para_almacenar = []

            for j in range(len(self.productos[i])):
                producto = self.productos[i][j]

                if producto.disponibilidad == True:
                    matriz_para_almacenar.append(producto)

            if matriz_para_almacenar:
                productos_disponibles.append(matriz_para_almacenar)

        return productos_disponibles
    
    
productos = [[
    productos("llanta_unidad", "montana", 400000, 5),
    repuestos("llanta_unidad", "pista", 500000, 9),
    repuestos("carenaje", "yamaha xt660", 1200000, 4),
    repuestos("motor", "yamaha xt660", 4000000, 3)
]]

c = concesionario(productos)