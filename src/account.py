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

    def processar_transacao(self, transacao: dict) -> list:
        """
        Processa uma nova transação, atualizando o limite e registrando-a,
        APENAS se o cartão estiver ativo E houver limite disponível.
        """
        # Early exit: cartão inativo
        if not self.cartao_ativo:
            return ['card-not-active']
        
        valor = transacao["valor"]
        
        # Early exit: limite insuficiente (verificação rápida antes de checar duplicidade)
        if valor > self.limite_disponivel:
            return ['insufficient-limit']
        
        # Check doubled transaction apenas se houver transações anteriores
        if self.transacoes:
            ultima = self.transacoes[-1]
            
            # Comparação otimizada: verifica loja e valor primeiro (mais barato)
            if transacao["loja"] == ultima["loja"] and valor == ultima["valor"]:
                # Usa get com default apenas uma vez por chamada
                tempo_atual = transacao.get("time") or datetime.now()
                tempo_anterior = ultima.get("time") or datetime.now()
                
                if tempo_atual - tempo_anterior <= timedelta(minutes=2):
                    return ['doubled-transaction']
        
        # Happy path: atualiza estado e registra transação
        self.limite_disponivel -= valor
        self.transacoes.append(transacao)
        
        return []


    