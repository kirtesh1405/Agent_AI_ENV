import os
from dash import Dash, Input, Output, State, ctx, html
from utils.rag_utils import run_rag_query, get_available_files

chat_memory = []

def register_query_callbacks(app: Dash):
    @app.callback(
        Output('selected-file', 'options'),
        Input('tabs', 'value')
    )
    def update_file_dropdown(tab):
        if tab == 'tab-chat':
            return [
                {'label': f.replace('.pdf', ''), 'value': f}
                for f in get_available_files()
            ]
        return []

    @app.callback(
        Output('chat-history', 'children'),
        Input('ask-btn', 'n_clicks'),
        State('selected-file', 'value'),
        State('user-query', 'value'),
        State('similarity-threshold-slider', 'value'),
        State('temperature-slider', 'value'),
        State('max-tokens-input', 'value')
    )
    def handle_query(n_clicks, selected_file, query, threshold, temp, max_tokens):
        if ctx.triggered_id != 'ask-btn' or not selected_file or not query:
            return ""

        answer = run_rag_query(
            query=query,
            filename=selected_file,
            threshold=threshold,
            temperature=temp,
            max_tokens=max_tokens
        )

        chat_memory.append({"role": "user", "text": query})
        chat_memory.append({"role": "ai", "text": answer})

        with open("chat_logs.txt", "w", encoding="utf-8") as f:
            for msg in chat_memory:
                f.write(f"{msg['role'].upper()}: {msg['text']}\n\n")

        chat_bubbles = []
        for msg in chat_memory:
            role_class = "user-msg" if msg["role"] == "user" else "ai-msg"
            chat_bubbles.append(html.Div(msg["text"], className=role_class))

        return chat_bubbles
