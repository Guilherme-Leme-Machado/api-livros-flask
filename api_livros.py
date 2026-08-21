from flask import Flask, jsonify, request
from validar_livro import ValidarLivros
from abrir_arquivo import AbrirArquivo

app = Flask(__name__)

@app.route("/API/livros", methods=["GET"])
def consultar_livro():

    try:
        livros = AbrirArquivo.ler_arquivo()
        return jsonify(livros), 200
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

@app.route("/API/livros/<int:id>", methods=["GET"])    
def consultar_livro_por_id(id):

    try:
        livros = AbrirArquivo.ler_arquivo()

        for livro in livros:
            if livro["id"] == id:
                return jsonify(livro), 200
        
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500
    
@app.route("/API/livros/autor/<autor>", methods=["GET"])
def consultar_livro_por_autor(autor):

    try:
        livros = AbrirArquivo.ler_arquivo()
        autor_buscado = autor.strip().lower()

        livros_autor = [
            livro
            for livro in livros
            if livro["autor"].lower() == autor_buscado
        ]

        if livros_autor:
            return jsonify(livros_autor), 200
        
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

@app.route("/API/livros", methods=["POST"])
def criar_livro():

    try:
        livro_criado = request.get_json()
        erro = ValidarLivros.validar_livro(livro_criado)

        if erro:
            return jsonify({"Erro" : erro}), 400
        
        livros = AbrirArquivo.ler_arquivo()
        maior_id = max(
            (
                livro["id"]
                for livro in livros
            ), 
            default=0
        )

        livro_criado = {
            "id" : maior_id + 1,
            "disponivel" : True,
            ** livro_criado
        }

        livros.append(livro_criado)
        AbrirArquivo.salvar_arquivo(livros)
        return jsonify(livro_criado), 201
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

@app.route("/API/livros/<int:id>", methods=["PUT"])
def alterar_livro(id):

    try:
        livro_criado = request.get_json()
        erro = ValidarLivros.validar_livro(livro_criado)

        if erro:
            return jsonify({"Erro" : erro}), 400
        
        livros = AbrirArquivo.ler_arquivo()
        for indice, livro in enumerate(livros):
            if livro["id"] == id:
                livro_criado = {
                    "id" : id,
                    "disponivel" : livro["disponivel"],
                    ** livro_criado
                }
                livros[indice] = livro_criado
                AbrirArquivo.salvar_arquivo(livros)
                return jsonify(livro_criado), 200
        
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

@app.route("/API/livros/<int:id>", methods=["PATCH"])    
def atualizar_livro(id):

    try:
        livro_criado = request.get_json()
        erro = ValidarLivros.validar_atualizacao(livro_criado)

        if erro:
            return jsonify({"Erro" : erro}), 400
        
        livros = AbrirArquivo.ler_arquivo()
        for livro in livros:
            if livro["id"] == id:
                livro.update(livro_criado)
                AbrirArquivo.salvar_arquivo(livros)
                return jsonify(livro), 200
        
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

@app.route("/API/livros/<int:id>", methods=["DELETE"])
def excluir_livro(id):

    try:
        livros = AbrirArquivo.ler_arquivo()
        for livro in livros:
            if livro["id"] == id:
                livros.remove(livro)
                AbrirArquivo.salvar_arquivo(livros)
                return jsonify({"Mensagem" : "Livro deletado com sucesso"}), 200
        
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500

@app.route("/API/livros/<int:id>/emprestar", methods=["POST"])    
def emprestar_livro(id):

    try:
        livros = AbrirArquivo.ler_arquivo()
    
        for livro in livros:
            if livro["id"] == id:
                if not ValidarLivros.validar_disponibilidade(livro):
                    return jsonify({"Erro" : "Livro não disponivel"}), 409
                livro["disponivel"] = False
                AbrirArquivo.salvar_arquivo(livros)
                return jsonify({"Mensagem" : "Livro emprestado com sucesso"}), 200
        
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500
    
@app.route("/API/livros/<int:id>/devolver", methods=["POST"])
def devolver_livro(id):

    try:
        livros = AbrirArquivo.ler_arquivo()

        for livro in livros:
            if livro["id"] == id:
                if ValidarLivros.validar_disponibilidade(livro):
                    return jsonify({"Erro" : "Livro ja esta disponivel"}), 409
                livro["disponivel"] = True
                AbrirArquivo.salvar_arquivo(livros)
                return jsonify({"Mensagem" : "Livro devolvido com sucesso"}), 200
        
        return jsonify({"Erro" : "Livro não encontrado"}), 404
    
    except FileNotFoundError:
        return jsonify({"Erro" : "Arquivo não encontrado"}), 500
    
app.run(port=5000, host="localhost",debug=True)