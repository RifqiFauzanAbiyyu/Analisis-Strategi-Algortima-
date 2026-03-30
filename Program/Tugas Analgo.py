import heapq
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

# =========================
# WARNA TERMINAL
# =========================
RESET = "\033[0m"
BOLD = "\033[1m"
MERAH = "\033[31m"
HIJAU = "\033[32m"
KUNING = "\033[33m"
BIRU = "\033[34m"
CYAN = "\033[36m"


# =========================
# DIJKSTRA
# =========================
def dijkstra(graf, lokasi_awal):
    jarak = {lokasi: float('inf') for lokasi in graf}
    sebelumnya = {lokasi: None for lokasi in graf}
    jarak[lokasi_awal] = 0

    antrean_prioritas = [(0, lokasi_awal)]

    while antrean_prioritas:
        jarak_sekarang, lokasi_sekarang = heapq.heappop(antrean_prioritas)

        if jarak_sekarang > jarak[lokasi_sekarang]:
            continue

        for tetangga, bobot in graf[lokasi_sekarang].items():
            jarak_baru = jarak_sekarang + bobot

            if jarak_baru < jarak[tetangga]:
                jarak[tetangga] = jarak_baru
                sebelumnya[tetangga] = lokasi_sekarang
                heapq.heappush(antrean_prioritas, (jarak_baru, tetangga))

    return jarak, sebelumnya


def ambil_rute_terpendek(sebelumnya, lokasi_awal, titik_evakuasi):
    rute = []
    lokasi = titik_evakuasi

    while lokasi is not None:
        rute.append(lokasi)
        lokasi = sebelumnya[lokasi]

    rute.reverse()

    if rute and rute[0] == lokasi_awal:
        return rute
    return []


# =========================
# VISUALISASI 
# =========================
def visualisasi_graf(graf, rute):
    G = nx.Graph()

    for node in graf:
        for tetangga, bobot in graf[node].items():
            G.add_edge(node, tetangga, weight=bobot)

    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G, pos,
        with_labels=True,
        node_size=3000,
        node_color="lightblue",
        font_size=7
    )

    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    if rute:
        edges_rute = list(zip(rute, rute[1:]))
        nx.draw_networkx_edges(
            G, pos,
            edgelist=edges_rute,
            width=3,
            edge_color="red"
        )

    plt.title("Visualisasi Rute Evakuasi Terpendek")
    plt.show()


# =========================
# LOAD DATASET → GRAF
# =========================
def load_graf_dari_excel(nama_file):
    df = pd.read_excel(nama_file)
    graf = {}

    for _, row in df.iterrows():
        asal = row["asal"]
        tujuan = row["tujuan"]
        jarak = row["jarak"]

        if asal not in graf:
            graf[asal] = {}
        if tujuan not in graf:
            graf[tujuan] = {}

        graf[asal][tujuan] = jarak
        graf[tujuan][asal] = jarak  # dua arah

    return graf


# =========================
# DATA GRAF EVAKUASI
# =========================
graf_evakuasi = load_graf_dari_excel("DataSetAnalgo.xlsx")
titik_evakuasi = 'Titik Evakuasi'


# =========================
# PROGRAM UTAMA
# =========================
while True:
    print(BOLD + CYAN + "\n=== PENENTUAN RUTE EVAKUASI TERPENDEK ===" + RESET)
    print(BOLD + "Daftar lokasi tersedia:" + RESET)

    for lokasi in graf_evakuasi:
        print(KUNING + "- " + lokasi + RESET)

    lokasi_awal = input("\nMasukkan lokasi awal evakuasi (atau ketik 'exit'): ").title()

    if lokasi_awal.lower() == 'exit':
        print(MERAH + "\nProgram dihentikan." + RESET)
        break

    if lokasi_awal not in graf_evakuasi:
        print(MERAH + "\nLokasi tidak valid! Silakan coba lagi." + RESET)
        continue

    jarak, sebelumnya = dijkstra(graf_evakuasi, lokasi_awal)
    rute = ambil_rute_terpendek(sebelumnya, lokasi_awal, titik_evakuasi)

    print(HIJAU + "\n=== HASIL EVAKUASI ===" + RESET)
    print(BIRU + f"Lokasi awal        : {RESET}{lokasi_awal}")
    print(BIRU + f"Titik evakuasi     : {RESET}{titik_evakuasi}")
    print(BIRU + f"Rute evakuasi      : {RESET}" + " → ".join(rute))
    print(BIRU + f"Total jarak tempuh : {RESET}{jarak[titik_evakuasi]} KM")

    visualisasi_graf(graf_evakuasi, rute)
