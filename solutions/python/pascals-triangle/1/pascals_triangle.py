"""Module to generate Pascal's triangle using recursion."""

def rows(row_count):
    """Return the first row_count rows of Pascal's triangle."""

    # Verificar si la cantidad de filas es negativa.
    if row_count < 0:
        raise ValueError("number of rows is negative")

    # Caso base: si no se solicitan filas, devolver una lista vacía.
    if row_count == 0:
        return []

    # Caso base: la primera fila siempre contiene un 1.
    if row_count == 1:
        return [[1]]

    # Llamada recursiva para obtener las filas anteriores.
    previous_rows = rows(row_count - 1)

    # Obtener la última fila del triángulo anterior.
    previous_row = previous_rows[-1]

    # Crear la nueva fila comenzando y terminando en 1.
    new_row = [1]

    # Sumar los valores consecutivos de la fila anterior.
    for index in range(len(previous_row) - 1):
        new_row.append(previous_row[index] + previous_row[index + 1])

    new_row.append(1)

    # Agregar la nueva fila al triángulo.
    previous_rows.append(new_row)

    return previous_rows