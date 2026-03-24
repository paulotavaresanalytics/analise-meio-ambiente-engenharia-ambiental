from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / 'data' / 'raw' / 'dados_ambientais.csv'
PROCESSED_FILE = BASE_DIR / 'data' / 'processed' / 'indicadores_resumo.csv'
ASSETS_DIR = BASE_DIR / 'assets'


def classificar_risco(row, referencia):
    score = 0
    if row['emissao_total_co2_ton'] > referencia['emissao_total_co2_ton'].median():
        score += 1
    if row['poluicao_media'] > 60:
        score += 1
    if row['desmatamento_total_ha'] > referencia['desmatamento_total_ha'].median():
        score += 1
    if row['qualidade_media_agua'] < 70:
        score += 1
    if row['temperatura_media_anual'] > 31:
        score += 1

    if score >= 4:
        return 'Alto'
    if score >= 2:
        return 'Médio'
    return 'Baixo'


def main():
    df = pd.read_csv(RAW_FILE)

    resumo = df.groupby(['cidade', 'uf'], as_index=False).agg(
        emissao_total_co2_ton=('emissao_co2_ton', 'sum'),
        poluicao_media=('indice_poluicao', 'mean'),
        desmatamento_total_ha=('area_desmatada_ha', 'sum'),
        qualidade_media_agua=('qualidade_agua_ica', 'mean'),
        temperatura_media_anual=('temperatura_media_c', 'mean')
    )

    resumo['classificacao_risco_ambiental'] = resumo.apply(
        lambda row: classificar_risco(row, resumo), axis=1
    )
    resumo = resumo.round(2)

    PROCESSED_FILE.parent.mkdir(parents=True, exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    resumo.to_csv(PROCESSED_FILE, index=False)

    # Gráfico 1 - Emissão de CO2
    resumo.sort_values('emissao_total_co2_ton', ascending=False).plot(
        x='cidade', y='emissao_total_co2_ton', kind='bar', legend=False, figsize=(9, 5)
    )
    plt.title('Emissão anual de CO₂ por cidade')
    plt.ylabel('Toneladas de CO₂/ano')
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / 'emissao_co2_por_cidade.png', dpi=150)
    plt.close()

    # Gráfico 2 - Qualidade da água
    resumo.sort_values('qualidade_media_agua').plot(
        x='cidade', y='qualidade_media_agua', kind='barh', legend=False, figsize=(9, 5)
    )
    plt.title('Qualidade média da água por cidade')
    plt.xlabel('ICA médio')
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / 'qualidade_agua.png', dpi=150)
    plt.close()

    # Gráfico 3 - Temperatura
    plt.figure(figsize=(9, 5))
    for cidade in ['Manaus', 'Cuiabá', 'Belém', 'Marabá']:
        sub = df[df['cidade'] == cidade]
        plt.plot(sub['mes'], sub['temperatura_media_c'], marker='o', label=cidade)

    plt.title('Temperatura média mensal')
    plt.ylabel('Temperatura média (°C)')
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig(ASSETS_DIR / 'temperatura_mensal.png', dpi=150)
    plt.close()

    print('Análise concluída com sucesso!')
    print(f'Resumo salvo em: {PROCESSED_FILE}')


if __name__ == '__main__':
    main()
