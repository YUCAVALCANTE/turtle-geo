"""Os lugares do jogo. A Enseada do Cordel, as vilas e os serviços são inventados; as coordenadas ficam na faixa do
litoral do Rio Grande do Norte para as contas darem números realistas. As capitais são reais (posição arredondada)."""

CAPITAIS = {  # nome: (lat, lon)
    "Natal": (-5.8, -35.2), "Recife": (-8.1, -34.9), "Salvador": (-13.0, -38.5), "Brasília": (-15.8, -47.9),
    "Belém": (-1.5, -48.5), "Manaus": (-3.1, -60.0), "Fortaleza": (-3.7, -38.5), "Rio de Janeiro": (-22.9, -43.2),
    "São Paulo": (-23.5, -46.6), "Porto Alegre": (-30.0, -51.2),
}
# A costa da enseada: terra ao sul e a oeste, mar ao norte e a leste
COSTA = [(-35.98, -5.06), (-35.90, -5.08), (-35.80, -5.07), (-35.70, -5.10), (-35.62, -5.16), (-35.56, -5.24), (-35.50, -5.27), (-35.42, -5.25),
         (-35.36, -5.20), (-35.30, -5.19), (-35.25, -5.23), (-35.22, -5.31), (-35.19, -5.40), (-35.15, -5.50), (-35.12, -5.60), (-35.10, -5.72)]
# a terra segue para o sul além de qualquer folha, para a beira do desenho nunca parecer uma praia
TERRA = [*COSTA, (-34.98, -6.2), (-34.9, -7.2), (-36.4, -7.2), (-36.4, -5.02), (-35.98, -5.06)]
JANELA = [-35.95, -5.55, -35.05, -4.95]
VILAS = {  # nome: (lat, lon)
    "Pedra Funda": (-5.10, -35.82), "Barra Nova": (-5.18, -35.63), "Enseada": (-5.29, -35.48), "Ponta do Farol": (-5.21, -35.33),
    "Areia Branca do Sul": (-5.34, -35.24), "Lagoa Seca": (-5.42, -35.60), "Boqueirão": (-5.46, -35.34),
}

# As quatro partes da terra da enseada. Elas encostam uma na outra e seguem a linha da costa.
PARTES = {  # nome: (região, anel em (lon, lat))
    "Pedra Funda": ("litoral", [(-35.98, -5.06), (-35.90, -5.08), (-35.80, -5.07), (-35.70, -5.10), (-35.62, -5.16), (-35.62, -5.36), (-35.98, -5.36)]),
    "Enseada": ("litoral", [(-35.62, -5.16), (-35.56, -5.24), (-35.50, -5.27), (-35.42, -5.25), (-35.42, -5.38), (-35.62, -5.36)]),
    "Ponta do Farol": ("litoral", [(-35.42, -5.25), (-35.36, -5.20), (-35.30, -5.19), (-35.25, -5.23), (-35.22, -5.31), (-35.19, -5.40), (-35.42, -5.38)]),
    "Lagoa Seca": ("sertao", [(-35.98, -5.36), (-35.62, -5.36), (-35.42, -5.38), (-35.19, -5.40), (-35.15, -5.50), (-35.13, -5.56), (-35.98, -5.56)]),
}
REGIAO = {"litoral": ("litoral", "coast"), "sertao": ("sertão", "backlands")}
# Serviços: (código, nome pt, nome en, tipo, região, atendimentos por dia ou None, lat, lon)
SERVICOS = [
    ("S01", "Posto da Enseada", "Enseada health post", "saude", "litoral", 40, -5.300, -35.495),
    ("S02", "Escola do Porto", "Port school", "escola", "litoral", 180, -5.290, -35.470),
    ("S03", "Posto Pedra Funda", "Pedra Funda health post", "saude", "litoral", None, -5.120, -35.815),
    ("S04", "Escola da Pedra", "Pedra school", "escola", "litoral", 95, -5.140, -35.840),
    ("S05", "Posto da Lagoa", "Lagoa health post", "saude", "sertao", 25, -5.430, -35.600),
    ("S06", "Escola da Lagoa", "Lagoa school", "escola", "sertao", None, -5.415, -35.620),
    ("S07", "Posto do Farol", "Lighthouse health post", "saude", "litoral", 30, -5.225, -35.330),
    ("S08", "Escola Boqueirão", "Boqueirão school", "escola", "sertao", 60, -5.470, -35.350),
    ("S09", "Posto Boqueirão", "Boqueirão health post", "saude", "sertao", None, -5.455, -35.335),
    ("S10", "Escola do Farol", "Lighthouse school", "escola", "litoral", 70, -5.240, -35.310),
    ("S11", "Posto Barra Nova", "Barra Nova health post", "saude", "litoral", 35, -5.200, -35.660),
    ("S12", "Posto da estrada", "Roadside health post", "saude", None, 20, -5.345, -35.700),
]
# Comunidades: (código, nome, pessoas, lat, lon)
COMUNIDADES = [
    ("C01", "Pedra Funda", 820, -5.110, -35.820), ("C02", "Barra Nova", 640, -5.185, -35.640), ("C03", "Enseada", 1500, -5.290, -35.480),
    ("C04", "Ponta do Farol", 410, -5.215, -35.340), ("C05", "Areia Branca do Sul", 530, -5.330, -35.250), ("C06", "Lagoa Seca", 390, -5.420, -35.600),
    ("C07", "Boqueirão", 270, -5.460, -35.340), ("C08", "Carnaubal", 180, -5.300, -35.880), ("C09", "Olho d'Água", 220, -5.480, -35.800),
    ("C10", "Riacho Fundo", 310, -5.340, -35.560), ("C11", "Mangue Verde", 150, -5.500, -35.520), ("C12", "Serrote", 95, -5.250, -35.740),
]

# Doze municípios inventados da Serra do Baião (fundo do mundo 07), numa grade torta com divisas irregulares
_NOMES = ["Mandacaru", "Alto do Sino", "Pedra Solta", "Ribeira Nova", "Juazeiro Alto", "Serra do Baião", "Cacimba Funda", "Três Umbus",
          "Barro Vermelho", "Lajedo Grande", "Feira Velha", "Poço da Onça"]
_POP = [18200, 9400, 412, 26100, 12800, 142000, 21500, 7600, 15300, 11900, 64300, 5200]
_CASOS = [55, 47, 3, 63, 41, 284, 97, 50, 38, None, 148, 13]  # casos de dengue em 2025, inventados


def _serra():
    import random
    r = random.Random(11)
    nx, ny, x0, y0, dx, dy = 4, 3, -37.6, -7.95, .52, .5
    no = {(i, j): (x0 + i * dx + r.uniform(-.13, .13), y0 + j * dy + r.uniform(-.12, .12)) for i in range(nx + 1) for j in range(ny + 1)}
    divisas = {}

    def divisa(a, b):
        """Linha irregular entre dois nós; a mesma nos dois sentidos, para os vizinhos encostarem."""
        k = (min(a, b), max(a, b))
        if k not in divisas:
            pts = [no[k[0]], no[k[1]]]
            for t in (.05, .028, .014):
                novo = [pts[0]]
                for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                    nx_, ny_ = ay - by, bx - ax
                    c = (nx_ ** 2 + ny_ ** 2) ** .5
                    d = r.uniform(-t, t)
                    novo += [((ax + bx) / 2 + nx_ / c * d, (ay + by) / 2 + ny_ / c * d), (bx, by)]
                pts = novo
            divisas[k] = pts
        return divisas[k] if a < b else divisas[k][::-1]
    ms = []
    for j in range(ny):
        for i in range(nx):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            anel = [p for a, b in zip(q, q[1:] + q[:1]) for p in divisa(a, b)[:-1]]
            k = j * nx + i
            ms.append((f"M{k + 1:02d}", _NOMES[k], _POP[k], _CASOS[k], [(round(x, 3), round(y, 3)) for x, y in anel]))
    return ms


SERRA = _serra()  # (código, nome, população, casos ou None, anel em (lon, lat))
JANELA_SERRA = [-37.85, -8.15, -35.4, -6.3]

# O rio do mundo 08: portos e caminhos de barco (inventados). km e minutos de barco a motor, rio cheio.
PORTOS = {  # id: (nome, lat, lon)
    "A": ("Boca do Igarapé", -3.42, -60.62), "B": ("Vila Tucumã", -3.12, -60.38), "C": ("Paraná do Meio", -3.38, -60.12), "D": ("Porto Samaúma", -3.02, -60.00),
    "E": ("Lago Verde", -3.50, -59.72), "F": ("Barra do Boto", -3.14, -59.62), "G": ("Vila Muiraquitã", -3.34, -59.30), "H": ("Alto da Pedra", -2.86, -59.44),
}
VIAS = [  # (a, b, km, min, pontos do meio em (lon, lat))
    ("A", "B", 46, 84, [(-60.56, -3.26), (-60.46, -3.24)]), ("A", "C", 61, 105, [(-60.46, -3.50), (-60.28, -3.40)]), ("B", "D", 51, 90, [(-60.26, -3.02), (-60.12, -3.10)]),
    ("B", "C", 46, 100, [(-60.30, -3.24), (-60.18, -3.24)]), ("C", "D", 45, 82, [(-60.10, -3.22), (-60.02, -3.16)]), ("C", "E", 53, 72, [(-60.00, -3.50), (-59.86, -3.44)]),
    ("D", "F", 47, 129, [(-59.88, -3.00), (-59.74, -3.12)]), ("E", "F", 43, 70, [(-59.70, -3.36), (-59.62, -3.26)]), ("E", "G", 55, 76, [(-59.58, -3.54), (-59.42, -3.40)]),
    ("F", "G", 47, 80, [(-59.52, -3.26), (-59.40, -3.24)]), ("D", "H", 69, 120, [(-59.84, -2.90), (-59.62, -2.94)]), ("F", "H", 40, 74, [(-59.58, -3.02), (-59.48, -2.98)]),
]
JANELA_RIO = [-60.85, -3.7, -59.1, -2.7]


# A imagem de satélite inventada do mundo 09: 24 colunas por 18 linhas, pixels de 10 m, refletância em %
def _satelite(depois=False):
    import math
    import random
    r = random.Random(5)
    verm, infra, classe = [], [], []
    for i in range(18):
        lv, li, lc = [], [], []
        for j in range(24):
            rio = 5.2 + 2.6 * math.sin(j / 4.2) + j * .16
            d = abs(i - rio)
            rocado = 11 <= i <= 14 and 3 <= j <= 8
            novo = depois and i <= 3 and 14 <= j <= 20 and (i, j) not in ((0, 14), (3, 20), (0, 20))
            if d < 1.15:
                c, v, n = "a", 6, 2
            elif novo or rocado:
                c, v, n = "s", 22, 28
            elif d < 2.3 or (12 <= i and j >= 17):
                c, v, n = "c", 10, 26
            else:
                c, v, n = "f", 4, 40
            lv.append(v + r.choice([-1, 0, 0, 1])); li.append(n + r.choice([-1, 0, 0, 1])); lc.append(c)
        verm.append(lv); infra.append(li); classe.append(lc)
    if depois:  # nuvem: sem leitura
        for i, j in [(15, 10), (15, 11), (16, 9), (16, 10), (16, 11), (16, 12), (17, 10), (17, 11)]:
            verm[i][j] = infra[i][j] = None
    return verm, infra, classe


SAT_ANTES, SAT_DEPOIS = _satelite(), _satelite(True)
