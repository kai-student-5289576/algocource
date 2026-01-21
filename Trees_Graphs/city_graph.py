"""
Граф туристичних місць міста Київ
"""

# 1. Визначення графу за допомогою кортежу з двома множинами: вершин та ребер (вулиць)

# Множина вершин (туристичні місця Києва)
vertices = {
    'Майдан_Незалежності',
    'Хрещатик',
    'Софійський_собор',
    'Золоті_ворота',
    'Андріївська_церква',
    'Пейзажна_алея',
    'Оперний_театр'
}

# Множина ребер (вулиці між місцями)
# Кожне ребро - це кортеж (місце1, місце2, назва_вулиці)
edges = {
    ('Майдан_Незалежності', 'Хрещатик', 'вул. Хрещатик'),
    ('Майдан_Незалежності', 'Оперний_театр', 'вул. Володимирська'),
    ('Хрещатик', 'Софійський_собор', 'Софійська площа'),
    ('Софійський_собор', 'Золоті_ворота', 'вул. Володимирська'),
    ('Золоті_ворота', 'Оперний_театр', 'вул. Володимирська'),
    ('Золоті_ворота', 'Андріївська_церква', 'Андріївський узвіз'),
    ('Андріївська_церква', 'Пейзажна_алея', 'Андріївський узвіз'),
    ('Пейзажна_алея', 'Софійський_собор', 'вул. Десятинна')
}

# Граф як кортеж
graph_tuple = (vertices, edges)

print("=" * 70)
print("1. ГРАФ У ВИГЛЯДІ КОРТЕЖУ З ДВОМА МНОЖИНАМИ")
print("=" * 70)
print(f"Вершини (туристичні місця): {vertices}")
print(f"\nРебра (вулиці):")
for edge in edges:
    print(f"  {edge[0]} -- {edge[2]} --> {edge[1]}")


# 2. Матриця суміжності

# Створюємо відсортований список вершин для індексації
vertices_list = sorted(list(vertices))
n = len(vertices_list)

# Створюємо словник для швидкого доступу до індексів
vertex_index = {v: i for i, v in enumerate(vertices_list)}

# Ініціалізуємо матрицю суміжності нулями
adjacency_matrix = [[0 for _ in range(n)] for _ in range(n)]

# Заповнюємо матрицю (граф неорієнтований, тому матриця симетрична)
for edge in edges:
    v1, v2, _ = edge
    i = vertex_index[v1]
    j = vertex_index[v2]
    adjacency_matrix[i][j] = 1
    adjacency_matrix[j][i] = 1  # неорієнтований граф

print("\n" + "=" * 70)
print("2. МАТРИЦЯ СУМІЖНОСТІ")
print("=" * 70)
print("\nІндекси вершин:")
for i, v in enumerate(vertices_list):
    print(f"  {i}: {v}")

print("\nМатриця суміжності:")
print("    ", end="")
for i in range(n):
    print(f"{i:3}", end="")
print()

for i in range(n):
    print(f"{i:3} ", end="")
    for j in range(n):
        print(f"{adjacency_matrix[i][j]:3}", end="")
    print(f"  {vertices_list[i]}")


# 3. Список суміжностей

# Створюємо словник, де ключ - вершина, значення - список суміжних вершин з вулицями
adjacency_list = {v: [] for v in vertices}

for edge in edges:
    v1, v2, street = edge
    adjacency_list[v1].append((v2, street))
    adjacency_list[v2].append((v1, street))  # неорієнтований граф

print("\n" + "=" * 70)
print("3. СПИСОК СУМІЖНОСТЕЙ")
print("=" * 70)
for vertex in sorted(adjacency_list.keys()):
    print(f"\n{vertex}:")
    for neighbor, street in adjacency_list[vertex]:
        print(f"  -> {neighbor} (через {street})")


# Додаткова візуалізація за допомогою бібліотеки networkx та matplotlib
print("\n" + "=" * 70)
print("ВІЗУАЛІЗАЦІЯ ГРАФУ")
print("=" * 70)

try:
    import networkx as nx
    import matplotlib.pyplot as plt

    # Створюємо граф
    G = nx.Graph()

    # Додаємо вершини
    G.add_nodes_from(vertices)

    # Додаємо ребра з вагами (назвами вулиць)
    for v1, v2, street in edges:
        G.add_edge(v1, v2, street=street)

    # Візуалізація
    plt.figure(figsize=(14, 10))
    pos = nx.spring_layout(G, k=2, iterations=50)

    # Малюємо вершини
    nx.draw_networkx_nodes(G, pos, node_color='lightblue',
                          node_size=3000, alpha=0.9)

    # Малюємо ребра
    nx.draw_networkx_edges(G, pos, width=2, alpha=0.6)

    # Малюємо підписи вершин
    nx.draw_networkx_labels(G, pos, font_size=10,
                           font_family='sans-serif')

    # Малюємо підписи ребер (назви вулиць)
    edge_labels = nx.get_edge_attributes(G, 'street')
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=8)

    plt.title('Граф туристичних місць Києва', fontsize=16, pad=20)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('city_graph.png', dpi=300, bbox_inches='tight')
    print("Граф збережено у файл 'city_graph.png'")
    plt.show()

except ImportError:
    print("Для візуалізації встановіть бібліотеки:")
    print("  pip install networkx matplotlib")
