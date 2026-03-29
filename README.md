# SBCCQ - Simulador de Redes Quânticas com Gerenciamento de Chaves

Um simulador de redes QKD (Quantum Key Distribution) para avaliação de políticas de gerenciamento de recursos de chaves sob diferentes condições de demanda.

## Visão Geral

Este projeto implementa um simulador de rede quântica que modela a distribuição de chaves quânticas entre múltiplos nós. A simulação abrange todas as camadas de rede necessárias (física, enlace, rede, transporte e aplicação) e permite a avaliação de diferentes políticas de gerenciamento de recursos sob variadas condições de carga.

### Contexto

Este trabalho foi desenvolvido como prototipagem para o artigo:
**"Gerenciamento de Recursos de Chaves em Redes QKD: Uma Avaliação de Políticas sob Condições de Alta Demanda"**

O simulador avalia como diferentes políticas de reabastecimento de chaves quânticas se comportam quando a demanda varia, medindo métricas como taxa de serviço, taxa de negação, ocupação de buffer e eventos de reabastecimento.

## Características Principais

- **Três Políticas de Gerenciamento Avaliadas:**
  - **Threshold**: Reabastece chaves quando o buffer cai abaixo de um limiar definido
  - **On-Demand**: Reabastece apenas quando solicitado
  - **Hybrid**: Combina características das políticas anteriores

- **Múltiplas Topologias de Rede:** Suporte para topologias em anel, linha e grade

- **Simulação Multicamadas:** Implementação completa das camadas de rede (física, enlace, rede, transporte, aplicação)

- **Geradores Quânticos:** Simulação de qubits e pares EPR (Einstein-Podolsky-Rosen) para distribuição de chaves

- **Análise de Cenários:** Avaliação sob diferentes condições de carga e parâmetros de configuração

## Estrutura do Projeto

```
quantumnet/
├── control/           # Controlador de rede e gerenciamento de políticas
├── layers/            # Implementação das camadas de rede
├── quantum/           # Componentes quânticos (qubits, EPR)
├── runtime/           # Sistema de simulação e relógio de hardware
├── topology/          # Definição de topologias de rede
└── utils/             # Utilitários e logging
```

## Experimentos

O projeto inclui três experimentos principais:

1. **Exp1 - Baseline**: Comparação das três políticas em condições normais
2. **Exp2 - Carga e Burst**: Avaliação sob diferentes cargas de trabalho (Moderada e Sobrecarga)
3. **Exp3 - Otimização de Limiares**: Análise da influência de diferentes valores de limiar na política threshold

### Métricas Coletadas

- **Taxa de Serviço (Service Rate)**: Proporção de solicitações de chaves atendidas com sucesso
- **Taxa de Negação (Denied Rate)**: Proporção de solicitações negadas devido a recursos indisponíveis
- **Ocupação Média do Buffer**: Quantidade média de bits armazenados no buffer
- **Eventos de Reabastecimento**: Número de vezes que as chaves foram reabastecidas

## Como Usar

### Instalação

```bash
pip install -r requirements.txt
```

### Executar Experimentos

```bash
python Run_experiments.py
```

Os resultados serão salvos em `resultados/` com arquivos CSV contendo dados detalhados e resumos estatísticos.

### Gerar Gráficos

```bash
python plot.py
```

## Dependências

- `networkx`: Manipulação de topologias de grafo
- `numpy`: Computações numéricas
- `pandas`: Análise de dados
- `pyyaml`: Carregamento de configurações
- `matplotlib`: Visualização de resultados

## Ambiente de Simulação

As simulações foram executadas em um ambiente com as seguintes especificações:

- **SO**: Debian GNU/Linux 12 (bookworm) x86_64
- **Kernel**: 6.1.0-37-amd64
- **CPU**: AMD Ryzen 7 3800X (16 cores) @ 4.200GHz
- **GPU**: NVIDIA GeForce RTX 2070 SUPER
- **Memória**: 16GB
- **Shell**: bash 5.2.15
