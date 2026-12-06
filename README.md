# Fase 5 - Fundamentos de Programacion
## Problema 3: Reabastecimiento de inventario

**Estudiante:** Julian Andres Guarnizo Ceballos  
**Programa:** Ingenieria de Sistemas  
**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)

### Descripcion
El programa utiliza una matriz de inventario con cinco articulos. Cada registro contiene el codigo, nombre, stock actual y stock minimo requerido.

La funcion `calcular_reabastecimiento()` determina la cantidad exacta que debe solicitarse:
- Si el stock actual es menor que el minimo, calcula `stock minimo - stock actual`.
- Si el stock actual es mayor o igual al minimo, devuelve `0`.

La funcion `generar_informe()` recorre la matriz y presenta el resultado de cada articulo, junto con el total de unidades que se deben solicitar.

### Ejecucion
Requiere Python 3. Para ejecutar desde una terminal:

```bash
python inventario.py
```

### Datos de prueba y resultado esperado

| Codigo | Articulo | Stock actual | Stock minimo | Cantidad a pedir |
|---|---|---:|---:|---:|
| A001 | Parlantes | 5 | 10 | 5 |
| A002 | Microfonos | 12 | 8 | 0 |
| A003 | Cables | 3 | 15 | 12 |
| A004 | Consolas | 7 | 10 | 3 |
| A005 | Luces LED | 20 | 15 | 0 |
| **Total** | | | | **20** |

### Enlaces de sustentacion
- Video YouTube: PENDIENTE DE AGREGAR
- Repositorio GitHub publico: PENDIENTE DE AGREGAR
