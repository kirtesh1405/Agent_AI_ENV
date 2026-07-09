from dash import html, dcc

def serve_layout():
    return html.Div([
        dcc.Tabs(id='tabs', value='tab-upload', children=[

            # TAB 1: DATA UPLOAD & PROCESSING
            dcc.Tab(label='📄 Data Upload & Processing', value='tab-upload', children=[
                html.Div([
                    html.H3("Upload PDFs", style={'color': 'white'}),

                    dcc.Upload(
                        id='upload-data',
                        children=html.Div(['Drag and Drop or ', html.A('Select PDF Files')]),
                        style={
                            'width': '100%', 'height': '60px',
                            'lineHeight': '60px', 'borderWidth': '1px',
                            'borderStyle': 'dashed', 'borderRadius': '5px',
                            'textAlign': 'center', 'margin': '10px',
                            'color': 'white'
                        },
                        multiple=True,
                        accept='.pdf'
                    ),

                    html.Div(id='file-list', style={'color': 'yellow', 'marginTop': '10px'}),

                    html.Label("Processing Options:", style={"color": "white", "marginTop": "20px"}),
                    dcc.Checklist(
                        id='processing-options',
                        options=[
                            {'label': 'Generate Summary', 'value': 'summary'},
                            {'label': 'Generate Q&A', 'value': 'qa'},
                            {'label': 'Build Vector DB', 'value': 'embedding'}
                        ],
                        value=['embedding'],
                        labelStyle={'display': 'block', 'color': 'white'}
                    ),

                    html.Button("🔄 Process Selected Files", id='process-btn', n_clicks=0, style={'marginTop': '20px'}),
                    html.Div(id='process-output', style={"color": "lime", "marginTop": "15px"})
                ], style={'padding': '20px'})
            ]),

            # TAB 2: RAG CHAT
            dcc.Tab(label='💬 Chat with RAG', value='tab-chat', children=[
                html.Div([
                    html.H3("Ask Questions from Your Documents", style={"color": "white"}),

                    html.Label("Select Vectorized PDF:", style={"color": "white"}),
                    dcc.Dropdown(id='selected-file', multi=False, placeholder="Choose a file..."),

                    html.Br(),
                    html.Label("Similarity Threshold:", style={"color": "white"}),
                    dcc.Slider(
                        id='similarity-threshold-slider',
                        min=0.0, max=1.0, step=0.05, value=0.7,
                        marks={i / 10: f"{i / 10:.1f}" for i in range(0, 11)},
                        tooltip={"placement": "bottom", "always_visible": True}
                    ),

                    html.Br(),
                    html.Label("LLM Temperature (0 = focused, 1 = creative):", style={"color": "white"}),
                    dcc.Slider(
                        id='temperature-slider',
                        min=0.0, max=1.0, step=0.1, value=0.7,
                        marks={i / 10: f"{i / 10:.1f}" for i in range(0, 11)},
                        tooltip={"placement": "bottom", "always_visible": True}
                    ),

                    html.Br(),
                    html.Label("Max Tokens:", style={"color": "white"}),
                    dcc.Input(
                        id='max-tokens-input',
                        type='number',
                        min=100, max=2000,
                        step=100,
                        value=500,
                        style={'width': '150px'}
                    ),

                    html.Br(), html.Br(),
                    dcc.Input(
                        id='user-query',
                        type='text',
                        placeholder='Ask your question here...',
                        style={'width': '100%', 'padding': '10px'}
                    ),
                    html.Button("Ask", id='ask-btn', n_clicks=0, style={"marginTop": "10px"}),

                    html.Hr(),

                    html.Div(id='chat-history', style={'color': 'white', 'marginTop': '15px'})
                ], style={'padding': '20px'})
            ])
        ]),
    ], style={'backgroundColor': '#111111', 'minHeight': '100vh', 'padding': '10px'})
