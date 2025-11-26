# Abordagem com herança
class DocumentoBase:
    def __init__(self, conteudo):
        self.conteudo = conteudo
    
    def formatar(self):
        return self.conteudo
    
    def imprimir(self):
        print(self.formatar())

class DocumentoHTML(DocumentoBase):
    def formatar(self):
        return f"{self.conteudo}"

class DocumentoJSON(DocumentoBase):
    def formatar(self):
        return f'{{"conteudo": "{self.conteudo}"}}'

# Uso da abordagem com herança
doc_html = DocumentoHTML("Exemplo de texto")
doc_json = DocumentoJSON("Exemplo de texto")
doc_html.imprimir()  # Saída: Exemplo de texto
doc_json.imprimir()  # Saída: {"conteudo": "Exemplo de texto"}

# -------------------------------------------

# Abordagem com composição
class Formatador:
    def formatar(self, conteudo):
        return conteudo

class FormatadorHTML(Formatador):
    def formatar(self, conteudo):
        return f"{conteudo}"

class FormatadorJSON(Formatador):
    def formatar(self, conteudo):
        return f'{{"conteudo": "{conteudo}"}}'

class Documento:
    def __init__(self, conteudo, formatador):
        self.conteudo = conteudo
        self.formatador = formatador
    
    def formatar(self):
        return self.formatador.formatar(self.conteudo)
    
    def imprimir(self):
        print(self.formatar())
    
    def trocar_formatador(self, novo_formatador):
        self.formatador = novo_formatador

# Uso da abordagem com composição
formatador_html = FormatadorHTML()
formatador_json = FormatadorJSON()
documento = Documento("Exemplo de texto", formatador_html)
documento.imprimir()  # Saída: Exemplo de texto

# Podemos trocar o formatador dinamicamente
documento.trocar_formatador(formatador_json)
documento.imprimir()  # Saída: {"conteudo": "Exemplo de texto"}
