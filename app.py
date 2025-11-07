from flask import Flask, render_template, redirect, request, session, flash
from db import *

app = Flask(__name__)
app.secret_key = "sistema"

#rota de login
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'GET':
        return render_template('login.html')
    
    if request.method == 'POST':
        nome = request.form['nome']
        senha = request.form['senha']

        usuario = buscar_usuario(nome, senha)

        if usuario:
            session['idUsuario'] = usuario['idUsuario']
            session['usuario'] = usuario['nome']
            return render_template('adm.html')
        else:
            flash('Usuário ou senha estão incorretos!')
            return redirect('/')


@app.route('/adm')
def adm():
    if 'usuario' not in session:
        return redirect('/')
    
    return render_template('adm.html')

@app.route('/logout')
def logout():
    session.clear() #apaga todas as sessoes
    return redirect('/')

@app.route('/produtos')
def produtos():
    if request.method == 'POST':
        termo= request.form['termo']

        produto_encontrado = buscar_produto(termo)
    produtos = listar_produtos()
    return render_template('produtos.html', produtos=produtos)

@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():
    if request.method == 'GET':
        return render_template('cadastrar.html')
    
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        categoria = request.form['categoria']
        quantidade = request.form['quantidade']
        estoque_minimo = request.form['estoque_minimo']

        sucesso = cadastrar_produto(nome, descricao, categoria, quantidade, estoque_minimo)
        if sucesso:
            flash('Produto cadastrado com sucesso!')
            return redirect('/produtos')
        else:
            flash('Erro ao cadastrar produto.')
            return redirect('/produtos')
        
@app.route('/editar/<int:id>', methods=['GET','POST'])
def editar (id):
    produtos = listar_produtos()
    produto_encontrado = None
    for p in produtos:
        if p['idProduto'] == id:
            produto_encontrado = p
            break
    if request.method == 'GET':
        return render_template('editar.html', produto=produto_encontrado)
    
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        categoria = request.form['categoria']
        quantidade = request.form['quantidade']
        estoque_minimo = request.form['estoque_minimo']

        sucesso = atualizar_produto(id,nome,descricao,categoria,quantidade,estoque_minimo)

        if sucesso:
            flash('Produto atualizado com sucesso!')
        return redirect('/produtos')
    
@app.route('/excluir/<int:id>')
def excluir(id):
    sucesso = excluir_produto(id)

    if sucesso: 
        flash('Produto excluido com sucesso!')
    return redirect('/produtos')
        

if __name__ == "__main__":
    app.run(debug=True)