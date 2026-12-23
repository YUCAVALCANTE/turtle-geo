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
