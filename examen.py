def mostrar_matriz(matriz, camino=None):
    for r in range(len(matriz)):
        fila = ""
        for c in range(len(matriz[0])):
            if camino and (r, c) in camino:
                fila += " * "  
            else:
                val = matriz[r][c]
                fila += f"{val:2} "
        print(fila)
    print("\n")

# Laberinto de comienzo para la edicicion del codigo
maze = [
    [1, 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    [1, 1, -1, 1, 1, 1, 0, 1, 1]
]
#Codigo
def resolver():
    rows, cols = 9, 9
    start, end = (8, 0), (0, 0)
    path = []
    
    def backtrack(r, c, lives, current_path):
        if lives <= 0: return None
        if (r, c) == end: return current_path + [(r, c)]
        for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in current_path:
                val = maze[nr][nc]
                if val != 0:
                    new_lives = lives + val if val < 0 else lives
                    res = backtrack(nr, nc, new_lives, current_path + [(r, c)])
                    if res: return res
        return None

    print("--- Laberinto Original ---")
    mostrar_matriz(maze)
    
    resultado = backtrack(start[0], start[1], 3, [])
    
    if resultado:
        print("--- ¡Camino encontrado! ---")
        print(f"Pasos: {resultado}")
        print("\n--- Matriz con camino marcado (*) ---")
        mostrar_matriz(maze, resultado)
    else:
        print("No se encontró un camino viable.")

resolver()