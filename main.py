#main.py

import random
import time
import os
from heapq import heappush, heappop

WIDTH, HEIGHT = 20, 20

WALL = '█'
PATH = ' '
VILAO = 'V'
REFUGIO = 'R'
CAMINHO = '*'
VISITADO = '.'

VILAO_POS = (HEIGHT - 1, 0)
REFUGIOS = {
    '1': (0, 0),
    '2': (0, WIDTH - 1),
    '3': (HEIGHT - 1, WIDTH - 1)
}

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def gerar_labirinto():
    labirinto = [[WALL for _ in range(WIDTH)] for _ in range(HEIGHT)]

    def carve_path(start, end):
        y, x = start
        ey, ex = end
        labirinto[y][x] = PATH
        while (y, x) != (ey, ex):
            if y < ey:
                y += 1
            elif y > ey:
                y -= 1
            elif x < ex:
                x += 1
            elif x > ex:
                x -= 1
            labirinto[y][x] = PATH

    for ref in REFUGIOS.values():
        carve_path(VILAO_POS, ref)

    for y in range(HEIGHT):
        for x in range(WIDTH):
            if labirinto[y][x] == WALL and random.random() < 0.3:
                labirinto[y][x] = PATH

    return labirinto

def mostrar_labirinto(labirinto, vilao_pos, refugio_pos, caminho=None, visitados=None):
    clear_screen()
    for y in range(HEIGHT):
        linha = ''
        for x in range(WIDTH):
            pos = (y, x)
            if pos == vilao_pos:
                linha += VILAO
            elif pos == refugio_pos:
                linha += REFUGIO
            elif caminho and pos in caminho:
                linha += CAMINHO
            elif visitados and pos in visitados:
                linha += VISITADO
            else:
                linha += labirinto[y][x]
        print(linha)

def heuristica(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(labirinto, start, goal, max_moves=1000):
    open_set = []
    heappush(open_set, (0 + heuristica(start, goal), 0, start))
    came_from = {}
    g_score = {start: 0}
    visitados = set()

    moves = 0

    while open_set:
        _, cost, current = heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path, True

        moves += 1
        if moves > max_moves:
            return None, False

        visitados.add(current)

        # Mostrar progresso a cada movimento
        mostrar_labirinto(labirinto, current, goal, caminho=None, visitados=visitados)
        print(f"Movimentos: {moves}/{max_moves}")
        time.sleep(0.05)

        for dy, dx in [(-1,0),(1,0),(0,-1),(0,1)]:
            ny, nx = current[0] + dy, current[1] + dx
            if 0 <= ny < HEIGHT and 0 <= nx < WIDTH:
                if labirinto[ny][nx] == WALL:
                    continue
                neighbor = (ny, nx)
                tentative_g_score = g_score[current] + 1
                if tentative_g_score < g_score.get(neighbor, float('inf')):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score = tentative_g_score + heuristica(neighbor, goal)
                    heappush(open_set, (f_score, tentative_g_score, neighbor))

    return None, False

def main():
    labirinto = gerar_labirinto()

    print("Pontos de Refúgio disponíveis:")
    print("1 - Canto superior esquerdo")
    print("2 - Canto superior direito")
    print("3 - Canto inferior direito")

    escolha = ''
    while escolha not in REFUGIOS:
        escolha = input("Escolha seu ponto de refúgio (1, 2 ou 3): ").strip()

    refugio = REFUGIOS[escolha]

    max_moves = 500

    print("Iniciando busca do vilão pelo refúgio escolhido...")
    time.sleep(1)

    caminho, encontrou = a_star(labirinto, VILAO_POS, refugio, max_moves)

    if encontrou:
        mostrar_labirinto(labirinto, VILAO_POS, refugio, caminho=caminho)
        print(f"Vilão encontrou o refúgio em {len(caminho)-1} movimentos! Vilão venceu!")
    else:
        mostrar_labirinto(labirinto, VILAO_POS, refugio)
        print(f"Vilão não encontrou o refúgio dentro do limite de {max_moves} movimentos. Você venceu!")

if __name__ == "__main__":
    main()
