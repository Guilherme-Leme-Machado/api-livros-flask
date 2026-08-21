import json

class AbrirArquivo:

    @staticmethod
    def ler_arquivo():

        with open("livros.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
        
    @staticmethod
    def salvar_arquivo(livros):

        with open("livros.json", "w", encoding="utf-8") as arquivo:
            json.dump(
                livros,
                arquivo,
                ensure_ascii=False,
                indent=4
            )