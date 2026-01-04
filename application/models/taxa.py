class Taxa:
    def __init__(self, taxa_id=None, taxa_nome=None, taxa_valor=None, taxa_procentagem=None):
        self.taxas = []  # Lista de taxas
        self.taxa_id = taxa_id
        self.taxa_nome = taxa_nome
        self.taxa_valor = taxa_valor
        self.taxa_procentagem = taxa_procentagem

    def obter_todas_taxas(self):
        return self.taxas

    def adicionar_taxa(self, taxa):
        self.taxas.append(taxa)

    def to_dict(self):
        return {
            'taxa_id': self.taxa_id,
            'taxa_nome': self.taxa_nome,
            'taxa_valor': self.taxa_valor,
            'taxa_procentagem': self.taxa_procentagem
        }
