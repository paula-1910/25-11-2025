import math
import time

# Lista de coordenadas
points = [
    (2, 3), (5, 4), (9, 6), (4, 7), (8, 1), (7, 2), (12, 5), (14, 3),
    (3, 10), (6, 8), (11, 11), (13, 9), (15, 6), (18, 2), (17, 7), (19, 4),
    (21, 3), (20, 8), (23, 5), (25, 7), (24, 1), (26, 4), (30, 2), (28, 9),
    (31, 7), (34, 6), (33, 3), (36, 8), (38, 5)
]

# Cálculo de distancia
def dist(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

# Fuerza bruta
def brute_force(points):
    min_dist = float('inf')
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            d = dist(points[i], points[j])
            if d < min_dist:
                min_dist = d
    return min_dist

# Divide y vencerás
def closest_pair(points):
    points_sorted = sorted(points, key=lambda p: p[0])
    return closest_pair_rec(points_sorted)

def closest_pair_rec(P):
    n = len(P)
    if n <= 3:
        return brute_force(P)
    
    mid = n // 2
    mid_x = P[mid][0]
    
    left = P[:mid]
    right = P[mid:]
    
    d_left = closest_pair_rec(left)
    d_right = closest_pair_rec(right)
    
    d = min(d_left, d_right)

    # Construir franja central
    strip = [p for p in P if abs(p[0] - mid_x) < d]
    strip.sort(key=lambda p: p[1])

    # Comparar solo con siguientes 6 puntos
    for i in range(len(strip)):
        for j in range(i + 1, min(i + 7, len(strip))):
            d = min(d, dist(strip[i], strip[j]))
    
    return d

# Medir tiempos
start = time.time()
min_brute = brute_force(points)
time_brute = time.time() - start

start = time.time()
min_dv = closest_pair(points)
time_dv = time.time() - start

# Resultados
print(" RESULTADOS ")
print("Método: Fuerza bruta")
print("Distancia mínima:", min_brute)
print("Tiempo estimado: {:.6f} s".format(time_brute))
print("Complejidad: O(n^2)")

print("\nMétodo: Divide y Vencerás")
print("Distancia mínima:", min_dv)
print("Tiempo estimado: {:.6f} s".format(time_dv))
print("Complejidad: O(n log n)")

print("\nReducción de complejidad: de O(n^2) a O(n log n)")
