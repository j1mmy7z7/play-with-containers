from .database import db


class Movie(db.Model):
    __tablename__ = "movies"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String)
    description = db.Column(db.String)

    def to_dict(self):
        return {"id": self.id, "title": self.title, "description": self.description}
