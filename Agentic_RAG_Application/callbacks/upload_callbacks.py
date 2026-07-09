from dash import Output, Input, State, html
from utils.rag_utils import build_vectorstore

def register_upload_callbacks(app):
    # [existing file upload callback stays here...]

    @app.callback(
        Output('process-output', 'children'),
        Input('process-btn', 'n_clicks'),
        State('processing-options', 'value'),
        State('upload-data', 'filename')
    )
    def process_documents(n_clicks, options, uploaded_files):
        if not n_clicks or not uploaded_files:
            return ""

        messages = []

        for filename in uploaded_files:
            if 'embedding' in options:
                try:
                    msg = build_vectorstore(filename)
                    messages.append(f"🧠 {msg}")
                except Exception as e:
                    messages.append(f"❌ Failed to build vector DB for {filename}: {str(e)}")

            if 'summary' in options:
                messages.append(f"📄 Summary generation not implemented yet for {filename}.")

            if 'qa' in options:
                messages.append(f"❓ Q&A generation not implemented yet for {filename}.")

        return html.Ul([html.Li(msg) for msg in messages])
