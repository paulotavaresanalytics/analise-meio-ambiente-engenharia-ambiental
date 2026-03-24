import math
from pathlib import Path

import numpy as np
import pandas as pd


def gerar_base():
    cities = [
        ('Manaus', 'AM', 1.2, 58, 230, 71, 31.5),
        ('Belém', 'PA', 1.1, 54, 210, 74, 31.1),
        ('São Luís', 'MA', 0.9, 62, 140, 69, 30.4),
        ('Palmas', 'TO', 0.8, 55, 180, 72, 29.8),
        ('Cuiabá', 'MT', 1.0, 67, 250, 66, 33.2),
        ('Porto Velho', 'RO', 0.95, 60, 220, 68, 31.8),
        ('Rio Branco', 'AC', 0.75, 49, 160, 76, 30.2),
        ('Marabá', 'PA', 1.05, 64, 240, 65, 32.0),
    ]
    months = [
        '2025-01', '2025-02', '2025-03', '2025-04', '2025-05', '2025-06',
        '2025-07', '2025-08', '2025-09', '2025-10', '2025-11', '2025-12'
    ]

    rng = np.random.default_rng(42)
    rows = []

    for month_idx, mes in enumerate(months, start=1):
        seasonal_temp = 1.2 * math.sin((month_idx - 1) / 12 * 2 * math.pi)
        seasonal_water = -2.5 * math.sin((month_idx - 1) / 12 * 2 * math.pi)
        seasonal_def = 25 * math.sin(((month_idx + 2) - 1) / 12 * 2 * math.pi)

        for cidade, uf, co2_base, pol_base, desm_base, agua_base, temp_base in cities:
            fator_atividade = rng.normal(1.0, 0.08)
            emissao = max(0.55, co2_base * 1000 * fator_atividade + rng.normal(0, 35))
            poluicao = max(25, pol_base + rng.normal(0, 5) + 0.04 * (emissao - 1000) / 10)
            desmat = max(30, desm_base + seasonal_def + rng.normal(0, 18))
            agua = max(45, min(95, agua_base + seasonal_water - 0.05 * (poluicao - pol_base) + rng.normal(0, 3)))
            temp = temp_base + seasonal_temp + rng.normal(0, 0.7)

            rows.append({
                'mes': mes,
                'cidade': cidade,
                'uf': uf,
                'emissao_co2_ton': round(emissao, 2),
                'indice_poluicao': round(poluicao, 2),
                'area_desmatada_ha': round(desmat, 2),
                'qualidade_agua_ica': round(agua, 2),
                'temperatura_media_c': round(temp, 2)
            })

    df = pd.DataFrame(rows)
    output = Path(__file__).resolve().parents[1] / 'data' / 'raw' / 'dados_ambientais.csv'
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False)
    print(f'Base gerada em: {output}')


if __name__ == '__main__':
    gerar_base()
