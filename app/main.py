from flask import Flask, jsonify, request, render_template, redirect, abort
from db import get_connection, init_db

app = Flask(__name__)
# Inicializa o banco de dados
init_db()

@app.route("/")
def index():
    """
    Rota principal que exibe todos os pokémons.
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM pokemon ORDER BY id")
    pokemons = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("index.html", pokemons=pokemons)

@app.route("/adicionar", methods=["POST"])
def adicionar():
    """
    Rota para adicionar um novo pokémon ao banco de dados.
    """
    nome = request.form.get("nome")
    descricao = request.form.get("descricao")
    tipos = request.form.get("tipos")
    altura = request.form.get("altura")
    peso = request.form.get("peso")
    geracao = request.form.get("geracao")
    habilidades = request.form.get("habilidades")
    imagem_url = request.form.get("imagem_url")

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO pokemon (nome, descricao, tipos, altura, peso, geracao, habilidades, imagem_url)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (nome, descricao, tipos, altura, peso, geracao, habilidades, imagem_url))
    conn.commit()
    cur.close()
    conn.close()
    return redirect("/")

@app.route("/pokemon", methods=["GET"])
def pokemon_list():
    """
    Rota para exibir a Pokédex completa, funcionando de forma similar à rota principal.
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM pokemon ORDER BY id")
    pokemons = cur.fetchall()
    cur.close()
    conn.close()
    # Reutiliza o mesmo template da página inicial para listar os pokémons.
    return render_template("index.html", pokemons=pokemons)

@app.route("/pokemon/<int:id>", methods=["GET"])
def pokemon_detail(id):
    """
    Rota para exibir os detalhes de um único pokémon, identificado pelo seu ID.
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM pokemon WHERE id = %s", (id,))
    # fetchone() é usado para obter um único resultado.
    pokemon = cur.fetchone()
    cur.close()
    conn.close()
    
    # Se um pokémon com o ID fornecido for encontrado, renderiza a página de detalhes.
    if pokemon:
        # Você precisará criar um template chamado 'pokemon_detail.html'
        # para exibir as informações de um único pokémon.
        return render_template("pokemon_detail.html", pokemon=pokemon)
    else:
        # Se nenhum pokémon for encontrado, retorna um erro 404 (Não Encontrado).
        abort(404, description="Pokémon não encontrado")

@app.route("/pokemon/<int:id>", methods=["DELETE"])
def pokemon_delete(id):
    """
    Rota para deletar um pokémon, identificado pelo seu ID.
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM pokemon WHERE id = %s", (id,))
    
    # cur.rowcount retorna o número de linhas afetadas. Se for 0, o ID não existia.
    if cur.rowcount == 0:
        cur.close()
        conn.close()
        # Retorna um erro 404 em formato JSON
        return jsonify({'success': False, 'message': 'Pokémon não encontrado'}), 404

    # Se a exclusão deu certo, comita a transação
    conn.commit()
    cur.close()
    conn.close()
    
    # Retorna uma resposta de sucesso em formato JSON
    return jsonify({'success': True, 'message': 'Pokémon deletado com sucesso'}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
