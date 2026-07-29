import pandas as pd
import streamlit as st

# 1. Titel
st.title("🏃 Mein interaktives Fitness-Dashboard")
st.write("Willkommen zu meinem allerersten Streamlit-Projekt!")

# 2. Daten
st.header("Meine Trainingsdaten")
daten = {
    "Tag": [
        "Montag",
        "Dienstag",
        "Mittwoch",
        "Donnerstag",
        "Freitag",
        "Samstag",
        "Sonntag",
    ],
    "Schritte": [4500, 8000, 12000, 6000, 10500, 15000, 3000],
    "Kalorien": [1800, 2100, 2500, 1950, 2400, 2800, 1600],
}
df = pd.DataFrame(daten)

# Checkbox zur Steuerung der Sichtbarkeit
if st.checkbox("Tabelle anzeigen"):
    st.dataframe(df)

# 3. Interaktivität (in der Sidebar)
st.sidebar.header("Einstellungen")

# Slider für Schritt-Ziel
ziel_schritte = st.sidebar.slider(
    "Mindestanzahl an Schritten:", 0, 20000, 5000, 1000
)

# Selectbox für die Wochentagauswahl
tages_auswahl = st.sidebar.selectbox(
    "Bestimmten Wochentag auswählen:",
    ["Alle"] + list(df["Tag"])
)

# Daten filtern (erst nach den Schritten)
gefilterte_daten = df[df["Schritte"] >= ziel_schritte]

# Wenn ein bestimmter Tag ausgewählt ist, filtern wir zusätzlich nach diesem Tag
if tages_auswahl != "Alle":
    gefilterte_daten = gefilterte_daten[gefilterte_daten["Tag"] == tages_auswahl]

st.write(f"Gefilterte Daten (ab {ziel_schritte} Schritten, Tag: {tages_auswahl}):")
st.dataframe(gefilterte_daten)

# 4. Visualisierung
st.header("📈 Mein Fortschritt")

if not gefilterte_daten.empty:
    chart_daten = gefilterte_daten.set_index("Tag")
    st.line_chart(chart_daten["Schritte"])
    st.bar_chart(chart_daten["Kalorien"])
else:
    st.warning("Keine Daten für die gewählte Kombination vorhanden!")

# 5. Layout (Spalten & Metriken)
st.header("🏆 Zusammenfassung")
col1, col2 = st.columns(2)

with col1:
    st.metric(label="Gesamtschritte", value=gefilterte_daten["Schritte"].sum())
with col2:
    st.metric(label="Gesamtkalorien", value=gefilterte_daten["Kalorien"].sum())