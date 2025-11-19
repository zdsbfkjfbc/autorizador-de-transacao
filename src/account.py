from datetime import datetime, timedelta

class Account:
    """
    Representa uma conta de um cliente no motor da autorização.
    """

    #1. A "Linha de Montagem" (o Construtor)
    def __init__(self, limite: float):

        #2. "Congela" o ingrediente 'limite' na conta
        self.limite_disponivel = limite

        #3. "Congela" o dado padrão (Atribuição, não comparação)
        self.cartao_ativo = True

        #4. Começa sem transações   
        self.transacoes = []

    # O "Molde" (Type Hint) agora precisa dizer que o método retorna uma LISTA
    def processar_transacao(self, transacao: dict):
        """
        Processa uma nova transação, atualizando o limite e registrando-a,
        APENAS se o cartão estiver ativo E houver limite disponível.
        """
        
        # Pega o valor do dict da transação
        valor_da_transacao = transacao["valor"]
        
        # --- NOSSO NOVO BLOCO "GREEN" (O Porteiro 1) ---
        # 1. O "Porteiro" que verifica o "Sad Path" do Cartão
        #    (O 'not' inverte: 'not True' é False, 'not False' é True)
        if not self.cartao_ativo:
            # Em vez de 'return' (None), RETORNE A VIOLAÇÃO
            return ['card-not-active']
        # --- FIM DO BLOCO "GREEN" ---

        # --- NOSSO NOVO BLOCO "GREEN" (Porteiro 2 - Doubled Transaction) ---
        # 1. Checar se a lista de transações NÃO está vazia
        if len(self.transacoes) > 0:

            # 2. Pegar a ÚLTIMA transação da lista
            # (O -1 é um atalho do Python para "pegar o último item")
            ultima_transacao = self.transacoes[-1]  

            mesma_loja = transacao["loja"] == ultima_transacao["loja"]
            mesmo_valor = transacao["valor"] == ultima_transacao["valor"]

            if mesma_loja and mesmo_valor:
                # Pega o horário da última transação
                tempo_atual = transacao.get("time", datetime.now())
                tempo_anterior = ultima_transacao.get("time", datetime.now())

                diferenca_tempo = tempo_atual - tempo_anterior

                if diferenca_tempo <= timedelta(minutes=2):
                    return ['doubled-transaction']

        # --- Porteiro 3 (Limite Suficiente - Já tínhamos) -
        if valor_da_transacao > self.limite_disponivel:
            return['insufficient-limit']
            

        # 4. O "Happy Path" (Só roda se os "Porteiros" deixarem)
        self.limite_disponivel = self.limite_disponivel - valor_da_transacao
        self.transacoes.append(transacao)

        # Se for aprovada, RETORNE UMA LISTA VAZIA
        return []


    