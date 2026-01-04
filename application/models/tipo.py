class Tipo:
    def __init__(
            self,
            tipo_id=None,  # ID do tipo
            tipo_nome=None,  # Nome do tipo
            tipo_nome_desc=None
    ):
        self.tipos = []  # Lista de tipos
        self.tipo_nome = tipo_nome  # Nome do tipo
        self.tipo_id = tipo_id  # ID do tipo
        self.tipo_nome_desc = tipo_nome_desc  # ID do tipo
        self.tipo = {  # Dicionário com os dados do tipo
            "tipo_id": self.tipo_id,  # ID do tipo
            "tipo_nome": self.tipo_nome,  # Nome do tipo
            "tipo_nome_desc": self.tipo_nome_desc,  # Nome do tipo
        }

    def obter_tipos(self):
        return self.tipos  # Retorna a lista de tipos

    def adicionar_tipo(self, tipo):
        self.tipos.append(tipo.tipo)  # Adiciona um tipo à lista de tipos

    def to_dict(self):
        return {
            "tipo_id": self.tipo_id,
            "tipo_nome": self.tipo_nome,
            "tipo_nome_desc": self.tipo_nome_desc
        }
