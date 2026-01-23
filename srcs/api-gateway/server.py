import os

from app import create_app
from waitress import serve

app = create_app()
port = os.getenv("PORT")
print(f"server running on port {port}")
serve(
    app,
    host="0.0.0.0",
    port=port,
)
