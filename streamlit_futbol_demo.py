# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd

demo_teams = {
    "Real Oviedo": {"xG": 0.95, "xGA": 2.08},
    "Espanyol": {"xG": 1.37, "xGA": 1.67},
    "Barcelona": {"xG": 2.5, "xGA": 0.8},
    "Real Madrid": {"xG": 2.3, "xGA": 0.9},
    "Atletico Madrid": {"xG": 1.8, "xGA": 1.1},
    "Sevilla": {"xG": 1.6, "xGA": 1.2}
}

def predict_match(home_team, away_team):
    home_stats = demo_teams.get(home_team, {"xG":1.0, "xGA":1.0})
    away_stats = demo_teams.get(away_team, {"xG":1.0, "xGA":1.0})
    
    xG_home = home_stats["xG"]
    xG_away = away_stats["xG"]
    xGA_home = home_stats["xGA"]
    xGA_away = away_stats["xGA"]
    
    total_goals = (xG_home + xG_away + xGA_home + xGA_away)/2
    over_under = "Üst 2.5" if total_goals > 2.5 else "Alt 2.5"
    btts = "Evet" if xG_home>1 and xG_away>1 else "Hayır"
    home_score = round((xG_home + xGA_away)/2, 1)
    away_score = round((xG_away + xGA_home)/2, 1)
    
    if over_under=="Üst 2.5" and btts=="Evet": comment="Gollü maç, karşılıklı gol yüksek"
    elif over_under=="Alt 2.5" and btts=="Hayır": comment="Düşük skorlu, karşılıklı gol düşük"
    else: comment="Orta tempolu maç, sürpriz gol olabilir"
    
    return {
        "Ev Takımı": home_team,
        "Dep Takımı": away_team,
        "Üst/Alt 2.5": over_under,
        "BTTS": btts,
        "Beklenen Skor": f"{home_score}-{away_score}",
        "Yorum": comment
    }

st.title("⚽ Futbol Tahmin Demo Programı")

home = st.text_input("Ev sahibi takım adı")
away = st.text_input("Deplasman takım adı")

if st.button("Tahmin Al"):
    result = predict_match(home, away)
    df = pd.DataFrame([result])
    
    st.dataframe(df.style.applymap(
        lambda x: 'background-color: #90ee90' if x in ["Üst 2.5","Evet"] else ('background-color: #ffcccb' if x in ["Alt 2.5","Hayır"] else '')
    ))
    
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(label="CSV İndir", data=csv, file_name="match_prediction_demo.csv", mime='text/csv')
