from flask import Flask, render_template, request, redirect
from models import db, Task

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///taskflow.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    tarefas = Task.query.all()
    return render_template("index.html", tarefas=tarefas)


@app.route("/add", methods=["POST"])
def add_task():
    titulo = request.form.get("titulo")
    descricao = request.form.get("descricao")
    prioridade = request.form.get("prioridade", "Média")

    if prioridade not in ["Baixa", "Média", "Alta"]:
        prioridade = "Média"

    if titulo:
        nova_tarefa = Task(
            titulo=titulo,
            descricao=descricao,
            prioridade=prioridade
        )
        db.session.add(nova_tarefa)
        db.session.commit()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete_task(id):
    tarefa = Task.query.get_or_404(id)
    db.session.delete(tarefa)
    db.session.commit()
    return redirect("/")


@app.route("/toggle/<int:id>")
def toggle_status(id):
    tarefa = Task.query.get_or_404(id)

    if tarefa.status == "pendente":
        tarefa.status = "concluida"
    else:
        tarefa.status = "pendente"

    db.session.commit()
    return redirect("/")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_task(id):
    tarefa = Task.query.get_or_404(id)

    if request.method == "POST":
        tarefa.titulo = request.form.get("titulo")
        tarefa.descricao = request.form.get("descricao")
        prioridade = request.form.get("prioridade", "Média")

        if prioridade not in ["Baixa", "Média", "Alta"]:
            prioridade = "Média"

        tarefa.prioridade = prioridade
        db.session.commit()
        return redirect("/")

    return render_template("edit.html", tarefa=tarefa)


if __name__ == "__main__":
    app.run(debug=True)
