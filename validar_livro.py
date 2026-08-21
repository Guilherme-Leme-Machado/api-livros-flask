class ValidarLivros:
    
    @staticmethod
    def validar_livro(livro):

        if livro is None:
            return "Modelo de requisição não é um JSON"
        
        if "titulo" not in livro or "autor" not in livro:
            return "Valores invalidos. Necessario titulo e autor"
        
        if livro.get("titulo", "").strip() == "" or livro.get("autor", "").strip() == "":
            return "Campos vazios"

    @staticmethod    
    def validar_atualizacao(livro):

        campos_permitidos = {"titulo", "autor"}
        if livro is None:
            return "Modelo de requisição não é um JSON"

        if not all(campo in campos_permitidos for campo in livro):
            return "Valores invalidos. Necessario titulo ou autor"

    @staticmethod    
    def validar_disponibilidade(livro):

        return livro["disponivel"]