from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            ano INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/livros")
def listar_livros():
    conn = sqlite3.connect("biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM livros")
    livros = cursor.fetchall()
    conn.close()
    return render_template("books.html", livros=livros)

@app.route("/adicionar", methods=["GET","POST"])
def adicionar():
    if request.method == "POST":
        titulo = request.form["titulo"]
        autor = request.form["autor"]
        ano = request.form["ano"]
        conn = sqlite3.connect("biblioteca.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO livros (titulo, autor, ano) VALUES (?, ?, ?)", (titulo, autor, ano))
        conn.commit()
        conn.close()
        return redirect("/livros")
    return render_template("add_book.html")

@app.route("/remover/<int:id>")
def remover(id):
    conn = sqlite3.connect("biblioteca.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM livros WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/livros")

if __name__ == "__main__":
    app.run(debug=True)
