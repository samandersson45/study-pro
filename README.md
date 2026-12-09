# STUDY PRO

En enkel studieportal byggd med Streamlit.

## Köra lokalt
1. Installera Python.
2. Öppna terminalen i projektmappen.
3. Kör:
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Publicera gratis på webben
1. Skapa ett konto på GitHub.
2. Skapa ett nytt repository och ladda upp `app.py` och `requirements.txt`.
3. Gå till https://share.streamlit.io/ och logga in med GitHub.
4. Välj repository, branch `main` och huvudfil `app.py`.
5. Tryck Deploy. Då får du en webbadress som hon kan öppna på mobil och dator.

Frågorna och faciten ligger i `app.py`. Appen bedömer inte fritext automatiskt ännu; hon jämför sitt svar med facit och markerar frågan som klar.
