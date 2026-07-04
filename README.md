# Análise de Sourcing com IA — Funil de Recrutamento

Análise de uma base fictícia de 601 candidatos em processo de sourcing/recrutamento, cobrindo todo o funil — do primeiro contato até a contratação — com identificação de gargalos, sinais de conversão e um modelo preditivo (Machine Learning) para priorizar candidatos.

Projeto desenvolvido como desafio técnico de processo seletivo.

---

## Perguntas respondidas

1. Quais estratégias de sourcing apresentam a melhor taxa de conversão?
2. Quais sinais indicam maior probabilidade de um candidato avançar no processo?
3. Quando vale a pena insistir em um candidato?
4. Em quais casos a probabilidade de conversão é baixa?
5. Existem padrões relevantes entre canais de recrutamento, recrutadores ou perfis de candidatos?

---

## Principais achados

- Conversão geral do funil (sourced → contratado): **~8,2%** (49 de 601 candidatos)
- Maior gargalo do funil: **Teste → Oferta**, com conversão de apenas **~31%** — não a triagem inicial
- **32% dos candidatos nunca respondem** ao primeiro contato — a maior perda em volume absoluto
- **Canal de sourcing isoladamente não é estatisticamente significativo** para prever contratação (qui-quadrado, p=0,83) — cuidado com decisões de budget baseadas só nessa métrica
- **Recrutador responsável é estatisticamente significativo** (p=0,0099), com ~4x de diferença entre o melhor e o pior desempenho
- Os sinais individuais mais fortes de conversão são os **scores de avaliação** (técnico, comportamental, gestor) e **anos de experiência** (p<0,05 em todos)
- **19,3% da base (116 candidatos) está "estagnada"** em alguma etapa sem decisão formal — a maior oportunidade prática de ganho rápido identificada
- Um modelo de regressão logística (AUC-ROC ≈ 0,76 em validação cruzada) transforma esses sinais em uma probabilidade de contratação por candidato, usada para gerar uma lista priorizada de reativação

Detalhamento completo, gráficos e o raciocínio por trás de cada achado estão no [notebook](notebooks/analise_sourcing.ipynb) e no relatório em PDF.

---

## Uso de IA no projeto

A etapa de Machine Learning (seção 7 do notebook) é o núcleo de IA da solução: um modelo de classificação (regressão logística, comparado com random forest) estima a **probabilidade de contratação de cada candidato** a partir de sinais disponíveis cedo no funil (scores de avaliação, experiência, canal, recrutador etc.), evitando vazamento de dados (features que só existem depois que o candidato já avançou foram excluídas de propósito). O modelo é usado de forma prática para gerar um ranking de priorização dos candidatos "estagnados" no funil — em vez de decisão manual/subjetiva sobre quem reativar.

O uso de IA generativa (assistente de codificação) no desenvolvimento da análise está descrito no relatório em PDF.

---

## Estrutura

```
sourcing-ia-analise/
├── data/
│   └── raw/
│       ├── mock_sourcing_dataset.xlsx   # base original recebida no desafio
│       └── mock_sourcing_dataset.csv    # mesma base, exportada em UTF-8
├── notebooks/
│   └── analise_sourcing.ipynb           # análise completa: funil, testes estatísticos, modelo e recomendações
├── outputs/
│   └── figures/                         # gráficos gerados pelo notebook
├── relatorio/
│   ├── relatorio_desafio_sourcing.pdf         # documento com abordagem, decisões, uso de IA e insights
│   └── apresentacao_desafio_sourcing.pptx     # apresentação (demonstração da solução)
└── src/
    └── loader.py                        # carga da base e reconstrução do funil real (a partir das datas de cada etapa)
```

---

## Como reproduzir

```bash
pip install -r requirements.txt
jupyter notebook notebooks/analise_sourcing.ipynb
```

O notebook lê a base diretamente de `data/raw/mock_sourcing_dataset.csv` via `src/loader.py`.

---

## Fonte dos dados

Base fictícia (`mock_sourcing_dataset`) fornecida como parte do desafio técnico, simulando um processo de sourcing/recrutamento real.
