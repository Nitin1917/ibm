# 📮 MailGuard: spam email detecting agent

Paste an email and the agent checks it, gives a verdict (spam, suspicious or safe), explains why and suggests what to do.

## How it works
1. **Observe**: takes the email text.
2. **Analyze**: a TF-IDF + Naive Bayes model, plus rule checks for urgency, money, private details and risky links.
3. **Decide**: risk = 60% model + 40% rules.
4. **Act and learn**: recommends an action and retrains from your corrections (for the current session).

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Limits
`data/emails.csv` holds only 30 hand-written examples for demonstration. For meaningful accuracy, replace it with a larger public dataset using the same `label,text` columns (`spam` / `ham`).
