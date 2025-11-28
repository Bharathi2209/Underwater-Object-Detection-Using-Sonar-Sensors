    # FIX: Run the server with the reloader disabled to prevent the Windows error
    # FIX: Run the server with the reloader disabled to prevent the Windows error
import pandas as pd
from dash import Dash, dcc, html
import plotly.graph_objects as go
from dash.dependencies import Output, Input
import os

# Initialize Dash app
app = Dash(__name__)
app.title = "Live Sonar Dashboard"

# Path to your simulation CSV file
CSV_FILE = "sonar_output.csv"

# --- Sonar Sensor Specifications ---
sensor_specs = {
    "Sensor Model": "JSN-SR04T ",
    "Operating Voltage": "DC 3.3V - 5V",
    "Measuring Range": "25cm - 450cm",
    "Beam Angle": "< 75 degrees",
    "Operating Frequency": "40 kHz",
    "Waterproof Level": "IP67 (Transducer only)",
    "Output Signal": "Pulse Width (Trig/Echo)",
    "Operating Temperature": "-20°C to 70°C"
}

# Function to load CSV safely
def load_data():
    if os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0:
        try:
            df = pd.read_csv(CSV_FILE, sep='\t', skiprows=1, names=['ANGLE', 'DISTANCE'])
            df = df.dropna()
            df['ANGLE'] = pd.to_numeric(df['ANGLE'], errors='coerce')
            df['DISTANCE'] = pd.to_numeric(df['DISTANCE'], errors='coerce')
            return df
        except pd.errors.EmptyDataError:
            return pd.DataFrame(columns=['ANGLE', 'DISTANCE'])
        except Exception as e:
            print(f"Warning: Could not process file. Error: {e}")
            return pd.DataFrame(columns=['ANGLE', 'DISTANCE'])
    else:
        return pd.DataFrame(columns=['ANGLE', 'DISTANCE'])

# Create sonar radar figure
def create_figure(df, sweep_angle, n):
    fig = go.Figure()
    blinking_color = 'red' if n % 2 == 0 else 'maroon'

    if not df.empty:
        detected_df = df[df['DISTANCE'] < 390]
        fig.add_trace(go.Scatterpolar(
            r=detected_df['DISTANCE'],
            theta=detected_df['ANGLE'],
            mode='markers',
            marker=dict(size=8, color=blinking_color, symbol='x'),
            name="Detected Objects"
        ))

    max_range = 450
    fig.add_trace(go.Scatterpolar(
        r=[0, max_range],
        theta=[sweep_angle, sweep_angle],
        mode='lines',
        line=dict(color='lime', width=3),
        name="Sweep Line"
    ))

    fig.update_layout(
        template='plotly_dark',
        title=" Live Sonar Sweep",
        polar=dict(
            bgcolor="#000000",
            angularaxis=dict(direction="clockwise", rotation=90, tickfont=dict(color="#00FFAA"), gridcolor="#003300"),
            radialaxis=dict(tickfont=dict(color="#00FFAA"), gridcolor="#003000", range=[0, max_range])
        ),
        showlegend=False,
        paper_bgcolor="#000000",
        plot_bgcolor="#000000",
        font=dict(color="#00FFAA"),
        margin=dict(l=40, r=40, t=80, b=40),
    )
    return fig

# App layout with the corrected line
app.layout = html.Div([
    html.H1(" Real-Time Sonar Dashboard (Simulation)", style={'textAlign': 'center', 'color': '#00FFAA'}),
    html.Div([
        html.Div([
            dcc.Graph(id='sonar-graph', style={'height': '80vh'}),
            # --- THIS IS THE CORRECTED LINE ---
            dcc.Interval(id='interval-component', interval=200, n_intervals=0)
        ], style={'width': '65%', 'display': 'inline-block', 'verticalAlign': 'top'}),
        html.Div([
            html.H3("Sensor Specifications", style={'textAlign': 'center', 'textDecoration': 'underline'}),
            html.Table([
                html.Tbody([
                    html.Tr([
                        html.Td(key, style={'fontWeight': 'bold', 'padding': '10px'}),
                        html.Td(value, style={'padding': '10px'})
                    ]) for key, value in sensor_specs.items()
                ])
            ], style={'width': '100%', 'marginTop': '30px', 'border': '1px solid #003300', 'borderRadius': '5px'})
        ], style={'width': '30%', 'display': 'inline-block', 'verticalAlign': 'top', 'padding': '20px', 'marginLeft': '2%'})
    ])
], style={'backgroundColor': '#000000', 'fontFamily': 'Courier New, monospace', 'color': '#00FFAA'})

# Callback for live updates
@app.callback(
    Output('sonar-graph', 'figure'),
    Input('interval-component', 'n_intervals')
)
def update_graph(n):
    df = load_data()
    sweep_angle = (n * 3) % 360
    return create_figure(df, sweep_angle, n)

if __name__ == '__main__':
    # Run the server with the reloader disabled to prevent the Windows error
    app.run(debug=True, use_reloader=False)