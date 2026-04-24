import os
os.system("cls")

IVA = 0.19
PRESUPUESTO_MAX = 50000000
PRESUPUESTO_10 = PRESUPUESTO_MAX * 1.10

datos_validados = False
while not datos_validados:
    
    try:
        nombre_proyecto = input("Ingrese el Nombre del Proyecto\n")
        cantidad_mcuadrados = int(input("Ingrese la Cantidad de Metros Cuadrados\n"))
        costo_xmcuadrado = int(input("Ingrese el Costo por Metro Cuadrado\n"))
        cantidad_trabajadores = int(input("Ingrese la Cantidad de Trabajadores\n"))
        pago_xtrabajador = int(input("Ingrese el Pago por Trabajador\n"))
    
        if cantidad_mcuadrados > 0 and costo_xmcuadrado > 0 and cantidad_trabajadores > 0 and pago_xtrabajador > 0:
            datos_validados = True
            costo_materiales = cantidad_mcuadrados * costo_xmcuadrado
            costo_manodeobra = cantidad_trabajadores * pago_xtrabajador
            costo_neto = costo_materiales + costo_manodeobra
            valor_iva = costo_neto * IVA
            valor_total = costo_neto + valor_iva
            valor_redondeado = round(valor_total, 2)
        else:
            print("Los valores deben ser Mayor a 0")
        if datos_validados:
            if valor_total < PRESUPUESTO_MAX:
                estado = "Dentro del Presupuesto"
                
            elif valor_total > PRESUPUESTO_MAX and valor_total < PRESUPUESTO_10:
                estado = "Presupuesto ajustado"
            
            else:
                estado = "Fuera de Presupuesto"
        
        print(f"Nombre del Proyecto: {nombre_proyecto}")
        print(f"Costo Total: {valor_redondeado}")
        print(f"Estado del Proyecto: {estado}")
        
        
    except:
        print("El valor ingresado debe ser numerico")
        
        


