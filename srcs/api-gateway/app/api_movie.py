import os

# from pathlib import Path
import requests
from apiflask import APIBlueprint
from flask import (
    Response,
    request,
)
from flask.json import jsonify

# current_dir = Path(__file__).resolve().parent
# env_path = current_dir / "./.env"

hostname = os.getenv("MOVIE_API_HOST")
port = os.getenv("MOVIE_API_PORT")
path = os.getenv("MOVIE_API_PATH")


inventory_url = f"http://{hostname}:{port}{path}"
# inventory_url = os.getenv("MOVIE_API")


Movies = APIBlueprint("Movie", __name__, url_prefix="/api/movies")


@Movies.route("", defaults={"path": ""}, methods=["GET", "POST", "DELETE"])
@Movies.route("/<path:path>", methods=["GET", "PUT", "DELETE"])
def forwad_movie_request(path):
    if path:
        target_url = f"{inventory_url}/{path}"
    else:
        target_url = inventory_url

    req_kwargs = {
        "method": request.method,
        "url": target_url,
        "headers": request.headers,
        "data": request.get_data(),
        "params": request.args,
    }

    try:
        resp = requests.request(**req_kwargs)

        return Response(
            resp.content,
            status=resp.status_code,
            headers=dict(resp.headers),
        )
    except Exception as e:
        return jsonify({"error[gateway]": str(e)})
