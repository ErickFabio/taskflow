from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(20), default="pendente")
    prioridade = db.Column(db.String(10), nullable=False, default="Média")

    def __repr__(self):
        return f"<Task {self.titulo}>"
