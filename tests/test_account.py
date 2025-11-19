from src.account import Account
from datetime import datetime, timedelta

# (No final de tests/test_account.py)

def test_processar_transacao_com_cartao_inativo():
    """
    Testa o "Sad Path" (Regra: 'card-not-active'):
    Uma transação deve ser rejeitada se o cartão estiver inativo.
    """
    # 1. SETUP (Criação do Objeto)
    conta = Account(limite=1000.0)
    
    # "Força" o estado do cartão para inativo
    conta.cartao_ativo = False
    
    # 2. AÇÃO (O que estamos testando)
    transacao = {"valor": 100, "loja": "Qualquer Loja"}
    resultado = conta.processar_transacao(transacao)

    # 3. ASSERT (Verificação)
    # O limite NÃO deve ter mudado
    assert conta.limite_disponivel == 1000.0
    # A transação NÃO deve ter sido registrada
    assert len(conta.transacoes) == 0

    assert resultado == ["card-not-active"]


def test_criar_conta_com_limite_e_status_corretos():
    """Testa o "Happy Path" do Construtor (__init__)."""
    conta = Account(limite=5000.0)
    assert conta.limite_disponivel == 5000.0
    assert conta.cartao_ativo is True

def test_conta_criada_nao_tem_transacoes():
    """Testa que uma conta nova não tem transações."""
    conta = Account(limite=1000)
    assert conta.transacoes == []

# (No final de tests/test_account.py)

def test_processar_transacao_happy_path():
    """
    Testa o "Happy Path" (Caminho Feliz) de uma transação:
    Uma transação deve ser aprovada e diminuir o limite.
    """
    # 1. SETUP (Criação do Objeto)
    conta = Account(limite=1000.0)
    
    # 2. AÇÃO (O que estamos testando)
    # Precisamos de um 'dict' para representar a transação
    # (Note as aspas na chave 'loja')
    transacao = {"valor": 100, "loja": "Padaria do Zé"}
    conta.processar_transacao(transacao) # <--- O MÉTODO QUE NÃO EXISTE!

    # 3. ASSERT (Verificação)
    # O limite deve ter diminuído
    assert conta.limite_disponivel == 900.0
    # A transação deve ter sido registrada na lista
    assert len(conta.transacoes) == 1
    assert conta.transacoes[0]["loja"] == "Padaria do Zé"


# (Dentro de tests/test_account.py)

# ... (os 3 testes anteriores ficam aqui) ...

def test_processar_transacao_com_limite_insuficiente():
    """
    Testa o "Sad Path" (Regra: 'insufficient-limit'):
    Uma transação maior que o limite deve ser rejeitada
    E DEVE retornar a violação 'insufficient-limit'.
    """
    # 1. SETUP
    conta = Account(limite=1000.0)
    transacao = {"valor": 1001, "loja": "Loja Cara"}
    
    # 2. AÇÃO (Agora, vamos "capturar" o retorno)
    resultado_da_violacao = conta.processar_transacao(transacao)

    # 3. ASSERT (Verificação)
    assert conta.limite_disponivel == 1000.0
    assert len(conta.transacoes) == 0
    
    # --- NOSSA NOVA LINHA "RED" ---
    # 4. O "Método" DEVE retornar a razão da falha
    assert resultado_da_violacao == ["insufficient-limit"] # <--- O NOVO ASSERT

def test_processar_transacao_duplicada_deve_ser_rejeitada():
    """
    Testa o "Sad Path" (Regra: 'doubled-transaction'):
    Uma transação não deve ser aprovada se for idêntica a uma
    transação anterior recente.        
    """
    # 1. SETUP (Criação do Objeto)
    conta = Account(limite=1000.0)
    
    # A transação que vamos duplicar
    transacao_1 = {"valor": 100, "loja": "Padaria do Zé"}
    
    # 2. AÇÃO (O que estamos testando)
    # Processa a primeira transação (deve passar)
    conta.processar_transacao(transacao_1)
    
    # Tenta processar a *mesma* transação de novo (deve falhar)
    resultado = conta.processar_transacao(transacao_1)

    # 3. ASSERT (Verificação)
    # O limite SÓ deve ter diminuído UMA VEZ
    assert conta.limite_disponivel == 900.0
    # A transação SÓ deve ter sido registrada UMA VEZ
    assert len(conta.transacoes) == 1

    assert resultado == ["doubled-transaction"]

# (No final de tests/test_account.py)

def test_processar_transacao_duplicada_DENTRO_do_intervalo():
    """Sad Path: Duplicada se for < 2 minutos."""
    conta = Account(limite=1000.0)
    agora = datetime.now()
    # 1 minuto depois (DENTRO da janela de duplicidade)
    um_minuto_depois = agora + timedelta(minutes=1)
    
    t1 = {"valor": 100, "loja": "Padaria", "time": agora}
    t2 = {"valor": 100, "loja": "Padaria", "time": um_minuto_depois}
    
    conta.processar_transacao(t1)
    resultado = conta.processar_transacao(t2) # Deve falhar

    assert resultado == ["doubled-transaction"]
    assert len(conta.transacoes) == 1

def test_processar_transacao_duplicada_FORA_do_intervalo():
    """Happy Path: NÃO é duplicada se for > 2 minutos."""
    conta = Account(limite=1000.0)
    agora = datetime.now()
    # 3 minutos depois (FORA da janela)
    tres_minutos_depois = agora + timedelta(minutes=3)
    
    t1 = {"valor": 100, "loja": "Padaria", "time": agora}
    t2 = {"valor": 100, "loja": "Padaria", "time": tres_minutos_depois}

    conta.processar_transacao(t1)
    resultado = conta.processar_transacao(t2) # Deve passar

    assert resultado == []
    assert len(conta.transacoes) == 2

# (No final de tests/test_account.py)

def test_processar_transacao_duplicada_DENTRO_do_intervalo():
    """Sad Path: Duplicada se for < 2 minutos."""
    conta = Account(limite=1000.0)
    agora = datetime.now()
    # 1 minuto depois (DENTRO da janela de duplicidade)
    um_minuto_depois = agora + timedelta(minutes=1)
    
    t1 = {"valor": 100, "loja": "Padaria", "time": agora}
    t2 = {"valor": 100, "loja": "Padaria", "time": um_minuto_depois}
    
    conta.processar_transacao(t1)
    resultado = conta.processar_transacao(t2) # Deve falhar

    assert resultado == ["doubled-transaction"]
    assert len(conta.transacoes) == 1

def test_processar_transacao_duplicada_FORA_do_intervalo():
    """Happy Path: NÃO é duplicada se for > 2 minutos."""
    conta = Account(limite=1000.0)
    agora = datetime.now()
    # 3 minutos depois (FORA da janela)
    tres_minutos_depois = agora + timedelta(minutes=3)
    
    t1 = {"valor": 100, "loja": "Padaria", "time": agora}
    t2 = {"valor": 100, "loja": "Padaria", "time": tres_minutos_depois}

    conta.processar_transacao(t1)
    resultado = conta.processar_transacao(t2) # Deve passar

    assert resultado == []
    assert len(conta.transacoes) == 2