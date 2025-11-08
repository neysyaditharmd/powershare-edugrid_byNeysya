import dash
from dash import dcc, html
import plotly.express as px
import plotly.io as pio
import pandas as pd
import dash_bootstrap_components as dbc 
import os 

# --- 1. Persiapan Data Dummy ---
data = {
    'Tanggal': pd.date_range(start='2025-01-01', periods=7),
    'Produksi_kWh': [110, 125, 120, 135, 140, 128, 130],
    'Konsumsi_kWh': [95, 97, 105, 99, 110, 102, 100]
}
df = pd.DataFrame(data)

df_share = pd.DataFrame({
    'Nama': ['Sekolah Harapan', 'UMKM Sinar Terang', 'Rumah Aulia', 'Puskesmas'],
    'Energi Surplus': ['+15 kWh', '+10 kWh', '-5 kWh', '+8 kWh'],
    'Status': ['Online', 'Online', 'Need Power', 'Online'],
    'Tombol': ['Share Energy', 'Share Energy', 'Request Power', 'Share Energy']
})

df_impact = pd.DataFrame({
    'Sektor': ['Sekolah', 'UMKM', 'Rumah Tangga'],
    'Persentase': [40, 35, 25]
})

# --- 2. Konfigurasi Warna Baru (Mode Cerah/Light Mode) ---
COLOR_PRIMARY = '#1ABC9C'   # Emerald Green (Aksen/Highlight)
COLOR_SECONDARY = '#F1C40F' # Solar Yellow (Aksen/Kartu)
COLOR_BACKGROUND = '#F8F9F9' # White Smoke (Latar belakang utama/Body)
COLOR_CARD_BG = '#FFFFFF'    # Putih (Latar belakang Kartu)
COLOR_TEXT_MAIN = '#2C3E50' # Charcoal Gray (Teks Utama)
COLOR_TEXT_SECONDARY = '#7F8C8D' # Abu-abu Sedang (Teks Sekunder)
FONT_FAMILY = "Inter, Poppins, sans-serif"
COLOR_AZURE = '#3498DB' 

# --- 3. Inisialisasi Aplikasi Dash ---
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server

# --- 4. Fungsi untuk Membuat Grafik & Auto-Save ---
def create_trend_graph(df, save_auto=False):
    """Grafik Tren Produksi vs Konsumsi Listrik."""
    fig = px.line(
        df,
        x='Tanggal',
        y=['Produksi_kWh', 'Konsumsi_kWh'],
        title='Tren Produksi vs Konsumsi Listrik (7 Hari Terakhir)',
        labels={'Produksi_kWh': 'Produksi (kWh)', 'Konsumsi_kWh': 'Konsumsi (kWh)'},
        color_discrete_map={'Produksi_kWh': COLOR_PRIMARY, 'Konsumsi_kWh': COLOR_AZURE}
    )
    # Ubah warna font grafik menjadi DARK (Text Kontras)
    fig.update_layout(
        plot_bgcolor=COLOR_CARD_BG, # Latar belakang plot putih
        paper_bgcolor=COLOR_CARD_BG, # Latar belakang kertas/kartu putih
        font=dict(family=FONT_FAMILY, color=COLOR_TEXT_MAIN), # Teks Utama Gelap
        title_font=dict(size=18, family='Poppins'),
        legend_title_text='',
        yaxis=dict(showgrid=True, gridcolor='#EEEEEE'), # Tambahkan gridline abu-abu muda
        xaxis=dict(showgrid=False)
    )
    
    if save_auto:
        filename = "powershare_trend_600dpi.png"
        try:
            pio.write_image(fig, filename, format="png", scale=8) 
            print(f"✅ Grafik tersimpan otomatis: {os.path.abspath(filename)}")
        except Exception as e:
            print(f"❌ Gagal menyimpan gambar otomatis. Error: {e}")
            
    return fig

def create_donut_chart(df):
    """Diagram Donat Distribusi Energi"""
    fig = px.pie(
        df,
        values='Persentase',
        names='Sektor',
        hole=.5,
        color_discrete_sequence=[COLOR_PRIMARY, COLOR_SECONDARY, COLOR_AZURE]
    )
    fig.update_layout(
        plot_bgcolor=COLOR_CARD_BG,
        paper_bgcolor=COLOR_CARD_BG,
        font=dict(family=FONT_FAMILY, color=COLOR_TEXT_MAIN),
        showlegend=False
    )
    fig.update_traces(textinfo='label+percent', textfont_color='white')
    return fig

# --- 5. Komponen Reusable (Kartu/Card) ---
def value_card(title, value, unit, icon, color=COLOR_PRIMARY):
    """Membuat kartu ringkasan cepat"""
    return dbc.Card(
        dbc.CardBody([
            html.Div([
                html.Span(icon, style={'fontSize': '24px', 'color': color, 'marginRight': '10px'}),
                html.H6(title, className="card-subtitle", style={'color': COLOR_TEXT_SECONDARY, 'fontSize': '12px', 'margin': 0})
            ], className="d-flex align-items-center mb-2"),
            html.H3(f"{value} {unit}", className="card-title", style={'color': COLOR_TEXT_MAIN, 'fontFamily': 'Roboto Mono, monospace', 'fontWeight': 'bold'})
        ]),
        # Latar belakang kartu putih, border tipis
        style={"backgroundColor": COLOR_CARD_BG, "border": f"1px solid #E0E0E0", "borderRadius": "12px", "boxShadow": "0 4px 12px rgba(0, 0, 0, 0.05)"}
    )

# --- 6. Layout Dashboard ---
# Atur latar belakang keseluruhan ke White Smoke
app.layout = html.Div(style={'backgroundColor': COLOR_BACKGROUND, 'minHeight': '100vh', 'padding': '20px'}, children=[
    
    # HEADER
    dbc.Row(dbc.Col(
        html.Div([
            html.Span("⚡", style={'fontSize': '30px', 'marginRight': '15px', 'color': 'white'}),
            html.H1("Welcome to PowerShare EduGrid", style={'color': 'white', 'fontWeight': 'bold', 'fontSize': '28px', 'margin': 0, 'fontFamily': 'Poppins'})
        ], style={'backgroundColor': COLOR_PRIMARY, 'padding': '15px', 'borderRadius': '12px', 'marginBottom': '20px', 'display': 'flex', 'alignItems': 'center', 'boxShadow': '0 4px 8px rgba(0, 0, 0, 0.1)'}),
        width=12
    )),

    dbc.Row([
        # Kolom Kiri - OVERVIEW & EDUGRID 
        dbc.Col([
            
            # A. Overview / Beranda (Ringkasan & Grafik)
            html.H2("A. Overview / Beranda", className="card-title", style={'marginBottom': '15px', 'color': COLOR_TEXT_MAIN, 'fontSize': '24px', 'fontFamily': 'Poppins'}),
            
            # Kartu Ringkasan
            dbc.Row([
                dbc.Col(value_card("Total Energi Diproduksi Hari Ini", 125, "kWh", "🔋", COLOR_PRIMARY), width=3),
                dbc.Col(value_card("Energi Digunakan", 97, "kWh", "💡", COLOR_AZURE), width=3),
                dbc.Col(value_card("Energi Dibagikan", 28, "kWh", "♻️", COLOR_PRIMARY), width=3),
                dbc.Col(value_card("Energi Terbarukan", 85, "%", "🌞", COLOR_SECONDARY), width=3),
            ], className="mb-4"),
            
            # Grafik Tren 
            dbc.Card(dbc.CardBody([
                dcc.Graph(
                    figure=create_trend_graph(df, save_auto=True), # Auto-save diaktifkan
                    config={
                        'displayModeBar': True, 
                        'toImageButtonOptions': {
                            'format': 'png',
                            'filename': 'powershare_edugrid_tren_manual', 
                            'scale': 8            
                        }
                    }
                )
            ]), style={"backgroundColor": COLOR_CARD_BG, "borderRadius": "12px", "marginBottom": "20px"}),

            # C. EduGrid Learning (Modul & Gamifikasi)
            html.H2("C. EduGrid Learning", className="card-title", style={'marginBottom': '15px', 'color': COLOR_TEXT_MAIN, 'fontSize': '24px', 'fontFamily': 'Poppins'}),
            dbc.Row([
                # Ganti latar belakang menjadi warna terang dengan opacity
                dbc.Col(html.Div("🧠 Modul 1: Cara Kerja Microgrid (selesai ✅)", style={'backgroundColor': f"{COLOR_PRIMARY}20", 'color': COLOR_TEXT_MAIN, 'padding': '10px', 'borderRadius': '5px', 'marginBottom': '5px', 'fontWeight': 'bold'}), width=4),
                dbc.Col(html.Div("🔌 Modul 2: Efisiensi Listrik Rumah Tangga (80%)", style={'backgroundColor': f"{COLOR_SECONDARY}20", 'color': COLOR_TEXT_MAIN, 'padding': '10px', 'borderRadius': '5px', 'marginBottom': '5px', 'fontWeight': 'bold'}), width=4),
                dbc.Col(html.Div("☀️ Modul 3: Energi Surya dan Hidro (45%)", style={'backgroundColor': f"{COLOR_PRIMARY}20", 'color': COLOR_TEXT_MAIN, 'padding': '10px', 'borderRadius': '5px', 'marginBottom': '5px', 'fontWeight': 'bold'}), width=4),
            ]),
            html.Button("Lihat Microgrid di Dunia Nyata (AR Mode)", id='ar-button', n_clicks=0, 
                        style={'backgroundColor': COLOR_AZURE, 'color': 'white', 'borderRadius': '25px', 
                               'border': 'none', 'padding': '10px 20px', 'marginTop': '15px', 'fontWeight': 'bold', 'boxShadow': '0 2px 4px rgba(0, 0, 0, 0.1)'}),
            
        ], width=7),

        # Kolom Kanan - POWERSHARE & IMPACT 
        dbc.Col([
            # B. PowerShare System
            html.H2("B. PowerShare System", className="card-title", style={'marginBottom': '15px', 'color': COLOR_TEXT_MAIN, 'fontSize': '24px', 'fontFamily': 'Poppins'}),
            dbc.Card(dbc.CardBody([
                html.P("Peta mini komunitas (Placeholder)", style={'textAlign': 'center', 'color': COLOR_TEXT_SECONDARY, 'marginBottom': '5px'}),
                # Placeholder untuk Peta
                html.Div(style={'height': '150px', 'backgroundColor': '#EEEEEE', 'borderRadius': '8px', 'marginBottom': '15px'}),
                
                # Tabel Daftar Pengguna Aktif
                html.Table([
                    html.Thead(html.Tr([html.Th(col, style={'padding': '8px', 'borderBottom': f'2px solid {COLOR_PRIMARY}', 'color': COLOR_TEXT_MAIN}) for col in df_share.columns])),
                    html.Tbody([
                        html.Tr([
                            html.Td(row['Nama'], style={'padding': '8px', 'color': COLOR_TEXT_MAIN}),
                            html.Td(row['Energi Surplus'], style={'color': COLOR_PRIMARY if '+' in row['Energi Surplus'] else 'red', 'padding': '8px'}),
                            html.Td(row['Status'], style={'padding': '8px', 'color': COLOR_TEXT_MAIN}),
                            html.Td(html.Button(f"🔁 {row['Tombol']}", style={'backgroundColor': COLOR_PRIMARY if 'Share' in row['Tombol'] else 'red', 'color': 'white', 'border': 'none', 'borderRadius': '18px', 'padding': '6px 12px'}))
                        ]) for index, row in df_share.iterrows()
                    ])
                ], style={'width': '100%', 'textAlign': 'left', 'borderCollapse': 'collapse', 'fontSize': '14px'}),

                html.P(f"Energi Dibagikan Hari Ini: 28 kWh 🔋 | 16 pengguna terhubung.", style={'color': COLOR_TEXT_MAIN, 'marginTop': '15px', 'fontWeight': 'bold'})
                
            ]), style={"backgroundColor": COLOR_CARD_BG, "borderRadius": "12px", "marginBottom": "20px", 'boxShadow': '0 4px 12px rgba(0, 0, 0, 0.05)'}),

            # D. Community & Impact
            html.H2("D. Community & Impact", className="card-title", style={'marginBottom': '15px', 'color': COLOR_TEXT_MAIN, 'fontSize': '24px', 'fontFamily': 'Poppins'}),
            dbc.Card(dbc.CardBody([
                dbc.Row([
                    dbc.Col(dcc.Graph(figure=create_donut_chart(df_impact), config={'displayModeBar': False}), width=6),
                    dbc.Col(html.Div([
                        html.H5("Dampak & Kontribusi", style={'color': COLOR_PRIMARY, 'fontFamily': 'Poppins'}),
                        html.P(f"Total Pengguna Aktif: 125 orang 👥", style={'fontSize': '14px', 'color': COLOR_TEXT_MAIN}),
                        html.P(f"Energi Tersimpan: 420 kWh ⚡", style={'fontSize': '14px', 'color': COLOR_TEXT_MAIN}),
                        html.P(f"Emisi CO₂ Dihemat: 1,2 ton 🌍", style={'fontSize': '14px', 'color': COLOR_TEXT_MAIN}),
                        html.Hr(style={'borderColor': '#E0E0E0'}),
                        html.P("Diskusi & Tips Hemat Energi", style={'color': COLOR_TEXT_SECONDARY, 'marginBottom': '8px', 'fontWeight': 'bold'}),
                        html.Button("+ Add Post", style={'backgroundColor': COLOR_SECONDARY, 'color': COLOR_TEXT_MAIN, 'borderRadius': '18px', 'border': 'none', 'padding': '6px 12px', 'fontWeight': 'bold'})
                    ]), width=6, style={'paddingTop': '20px'})
                ])
            ]), style={"backgroundColor": COLOR_CARD_BG, "borderRadius": "12px", 'boxShadow': '0 4px 12px rgba(0, 0, 0, 0.05)'}),

        ], width=5)
    ], className="g-4"),
])

if __name__ == '__main__':
    # Pastikan 'create_trend_graph(df, save_auto=True)' dipanggil di layout untuk auto-save.
    app.run(debug=True)