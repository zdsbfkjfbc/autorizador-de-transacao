🏦 Autorizador de Transações (Desafio de Lógica & Backend)

Este projeto consiste na implementação de um **Motor de Regras de Autorização** para transações financeiras, inspirado em desafios técnicos de grandes fintechs (como Nubank).

O objetivo foi construir o "núcleo" (Core Domain) de um sistema bancário, focando puramente em lógica de negócio complexa, orientação a objetos e qualidade de código, sem a complexidade de frameworks web neste primeiro momento.

🛠 Tecnologias e Ferramentas

  * **Linguagem:** Python 3.11+
  * **Testes:** Pytest
  * **Versionamento:** Git & GitHub
  * **Ambiente:** Virtualenv (.venv)

🧠 Conceitos Aplicados (O que eu aprendi)

Este projeto foi desenvolvido durante um sprint intensivo de estudos de Backend, com foco em práticas de Engenharia de Software de nível Pleno:

  * **TDD (Test-Driven Development):** 100% do código foi guiado por testes. Todo método nasceu de um teste falhando ("Red") para uma implementação mínima ("Green") e posterior melhoria ("Refactor").
  * **OOP (Orientação a Objetos):** Uso de Classes para encapsulamento de estado (`Account`), garantindo que dados sensíveis (como saldo e transações) sejam manipulados apenas por métodos autorizados.
  * **Clean Code & Guard Clauses:** Substituição de `if/else` aninhados por "Cláusulas de Guarda" (Porteiros), tornando a leitura do fluxo de aprovação linear e limpa.
  * **Imutabilidade e Retornos Claros:** O método de processamento não é "mudo"; ele retorna explicitamente as violações de regra de negócio (ex: `['insufficient-limit']`).
  * **Lógica Temporal:** Implementação de regras baseadas em janelas de tempo (`datetime`) para detectar fraudes de transação duplicada.

📋 Regras de Negócio Implementadas

O autorizador valida as seguintes regras para cada transação:

1.  **Inicialização:** A conta deve ser criada com um limite e cartão ativo.
2.  **Card Not Active:** Rejeita transações se o cartão não estiver ativo.
3.  **Doubled Transaction:** Rejeita transações idênticas (mesmo valor e loja) que ocorram em um intervalo menor que 2 minutos.
4.  **Insufficient Limit:** Rejeita transações que ultrapassem o limite disponível.
5.  **Happy Path:** Se todas as regras passarem, o limite é debitado e a transação é adicionada ao histórico.

 🚀 Como Rodar o Projeto

 1\. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/autorizador-de-transacao.git
cd autorizador-de-transacao
```

*(Substitua `SEU_USUARIO` pelo seu nome de usuário do GitHub)*

 2\. Prepare o ambiente

```bash
# Crie o ambiente virtual (Windows)
python -m venv .venv

# Ative o ambiente
.\.venv\Scripts\activate

# Instale as dependências (apenas pytest por enquanto)
pip install pytest
```

3\. Execute os Testes (A mágica acontece aqui)

Como este é um projeto de lógica pura (sem API ainda), a execução principal se dá através da suíte de testes automatizados.

```bash
pytest -v
```

Você verá a validação de todos os cenários (sucesso, falha por limite, falha por tempo, etc.) rodando passo a passo.

-----

*Desenvolvido por Vinícius Paes Landim Ramos como parte do projeto de aceleração para Backend Python.*