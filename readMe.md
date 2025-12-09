# 🏦 CreditFlow AI: Automação de Duplicata Escritural

> MVP desenvolvido para automatizar a esteira de análise de crédito frente ao aumento de volume regulatório (Duplicata Escritural).

## 1. O Problema e o Contexto
Com a nova regulamentação da **Duplicata Escritural**, estima-se que o volume de operações bancárias aumentará em **10x**. O processo atual de análise de crédito é manual ("carpintaria intelectual"), lento e propenso a gargalos.

**O Desafio:** Criar uma automação que ingere dados financeiros brutos e entrega um parecer de crédito pronto para validação humana, evitando o colapso operacional do time de analistas.

---

## 2. A Solução (Arquitetura)

A solução utiliza uma abordagem híbrida: **Cálculo Determinístico (Python/Pandas)** para matemática financeira exata e **IA Generativa (LLM)** para raciocínio qualitativo e redação.

### Seleção de Tarefas (Baseado no O*NET)
Para compor o workflow, selecionamos 3 tarefas sequenciais do dataset O*NET de analistas de crédito:

| Ordem | Tarefa O*NET | Implementação Técnica |
| :--- | :--- | :--- |
| **1º** | **Task 3:** Generate financial ratios... | **Engine Financeira:** Python calcula liquidez e solvência sem alucinações. |
| **2º** | **Task 1:** Analyze credit data... | **Engine de IA:** LLM analisa os índices e determina o grau de risco. |
| **3º** | **Task 4:** Prepare reports... | **Gerador de Texto:** LLM redige o Memo de Crédito formal. |

### Fluxo de Dados
1.  **Ingestão:** Recebimento do JSON da Duplicata + Balanço da Empresa.
2.  **Processamento:** `Pandas` calcula KPIs (Liquidez, EBITDA, Alavancagem).
3.  **Raciocínio:** `OpenAI GPT-4` recebe os KPIs e aplica a política de crédito.
4.  **Saída:** Geração de um relatório `.txt` ou JSON com a decisão sugerida.

---

## 3. Como Executar

### Pré-requisitos
* Python 3.9+
* Chave de API da OpenAI (ou similar)

### Instalação
```bash
pip install -r requirements.txt