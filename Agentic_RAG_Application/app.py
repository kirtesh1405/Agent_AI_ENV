from dash import Dash
from layout.layout import serve_layout
from callbacks.upload_callbacks import register_upload_callbacks
from callbacks.query_callbacks import register_query_callbacks

app = Dash(__name__, suppress_callback_exceptions=True)
app.title = "Agentic RAG App"
app.layout = serve_layout()

register_upload_callbacks(app)
register_query_callbacks(app)

if __name__ == "__main__":
    app.run(debug=True)
