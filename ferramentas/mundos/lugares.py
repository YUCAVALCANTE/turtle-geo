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
TERRA = [*COSTA, (-36.4, -5.72), (-36.4, -5.02), (-35.98, -5.06)]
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
