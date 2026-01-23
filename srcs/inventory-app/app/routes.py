from flask import Blueprint, request
from flask.json import jsonify

from .database import db
from .models import Movie

bp = Blueprint("movies", __name__, url_prefix="/api")


@bp.route("/movies", methods=("GET", "POST", "DELETE"))
def handle_movies():
    if request.method == "GET":
        # we get the movie by name
        if "title" in request.args:
            title = request.args.get("title")
            return get_movies(title)
        else:
            # we get all the movies
            return get_movies()
    elif request.method == "POST":
        # we create the movie to the database
        data = request.get_json()
        return create_movies(data)
    elif request.method == "DELETE":
        # delete all movies in the databse
        # # This deletes all rows in the 'movies' table
        return delete_movies()


def get_movies(title=None):
    try:
        if title:
            movie = Movie.query.filter_by(title=title).first()
            if movie:
                return jsonify({"movie": movie.to_dict()}), 200
            else:
                return jsonify({"message": "movie not found"}), 404
        else:
            movies = Movie.query.all()
            if movies:
                return jsonify({"movies": [movie.to_dict() for movie in movies]}), 200
            else:
                return jsonify({"message": "no movies in database"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def create_movies(data: dict):
    try:
        if not data or "title" not in data or "description" not in data:
            return jsonify({"error": "Missing data"}), 400
        new_movie = Movie(title=data["title"], description=data["description"])
        db.session.add(new_movie)
        db.session.commit()
        return jsonify({"title": new_movie.title, "id": new_movie.id}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def delete_movies():
    try:
        db.session.query(Movie).delete()
        db.session.commit()
        return jsonify({"message": "movies deleted successfully"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": f"database deletion: {str(e)}"}), 500


# handle movies data with id
@bp.route("/movies/<int:id>", methods=("GET", "PUT", "DELETE"))
def handle_movies_by_id(id: int):
    if request.method == "GET":
        return get_movie_by_id(id)
    elif request.method == "PUT":
        data = request.get_json()
        return update_movie_by_id(id, data)
    elif request.method == "DELETE":
        return delete_movie_by_id(id)


def get_movie_by_id(id: int):
    try:
        movie = Movie.query.filter_by(id=id).first()
        if movie:
            return jsonify({"movie": movie.to_dict()}), 200
        else:
            return jsonify({"movie": "movie not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def update_movie_by_id(id: int, data: dict):
    try:
        movie = Movie.query.filter_by(id=id).first()
        if movie:
            if "title" in data:
                movie.title = data["title"]
            if "description" in data:
                movie.description = data["description"]
            db.session.commit()
            return jsonify({"message": "movie updated successfully"}), 200
        else:
            return jsonify({"error": "movie not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500


def delete_movie_by_id(id: int):
    try:
        movie = Movie.query.filter_by(id=id).first()
        if movie:
            db.session.delete(movie)
            db.session.commit()
            return jsonify(
                {"message": f"sucessfully deleted the movie {movie.title}"}
            ), 200
        else:
            return jsonify({"error": "movie not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500
