from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Item(db.Model):
    __tablename__ = "authors"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column("name", db.String(120), nullable=False)
    surname = db.Column("surname", db.String(120), nullable=False)
    def to_dict(self):
        return {"name": self.name, "surname": self.surname, "id": self.id}
