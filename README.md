# Projeto de agentes: avaliação de projetos de pesquisa

Protótipo que classifica projetos como **recomendado**, **revisão** ou **não recomendado**, com base em um edital sintético.

## Execução

    python main.py --case P05
    python main.py --ablation

## Agentes

- **Regras:** verifica relevância, metodologia, viabilidade, documentação e ética, exibindo o rastro.
- **Bayesiano:** calcula a distribuição posterior das três classes a partir de priors e evidências.
- **LLM protocolar:** interpreta a descrição segundo os critérios E-01 a E-04 e justifica a decisão.
- **Neuro-simbólico:** extrai fatos estruturados do texto, valida esses fatos e os entrega a um motor de regras.

## Protocolos do edital

- E-01: projeto relevante, metodologicamente adequado e viável pode ser recomendado.
- E-02: ausência de relevância ou metodologia adequada impede a recomendação.
- E-03: pendência ética exige revisão antes da aprovação.
- E-04: dados ou documentos insuficientes exigem revisão.

## Casos e demo

A base contém 10 casos, incluindo dados faltantes e ambiguidade. O caso P05 é indicado para a demo: possui metodologia e viabilidade, mas apresenta uma pendência de consentimento, permitindo observar conflito entre agentes.

## Declaração de uso de LLM

O agente usa um adaptador protocolar offline (heuristica-edital-v1) para execução reprodutível. Se o grupo conectar um modelo externo, registre nome, versão, prompt, finalidade e como o JSON foi validado. A IA foi usada no desenvolvimento deste esqueleto para apoiar código, texto e casos; o grupo deve revisar manualmente regras, gabaritos, fontes e resultados.

Limitações: textos ambíguos e campos ausentes podem produzir classificações diferentes; por isso o sistema exibe evidências, rastros, confiança e fatos extraídos.

## Estrutura do relatório

1. problema e edital; 2. arquitetura; 3. cooperação e conflitos; 4. base de casos; 5. resultados; 6. ablação; 7. contribuição única de cada paradigma; 8. declaração de LLM e limitações.
