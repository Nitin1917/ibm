# 📮 MailGuard: Spam Email Detecting Agent

MailGuard is an interactive agent that checks an email, marks it as **Spam**, **Suspicious** or **Safe**, explains the decision and suggests what to do next.

## Features
- Verdict stamp with a risk score
- Highlights the warning words in the email
- Explains which checks were triggered
- Recommends an action
- Learns from your corrections during the session
- Built-in sample emails and session history

## How it works
1. **Observe:** reads the email text you paste.
2. **Analyze:** runs a TF-IDF + Multinomial Naive Bayes model and rule-based checks (urgency, money or prizes, private details, risky links, click prompts, shouting).
3. **Decide:** risk score = 60% model + 40% rules.
4. **Act:** shows the verdict and a recommendation.
5. **Learn:** retrains when you correct it.

| Risk score | Verdict |
|---|---|
| 65% and above | Spam |
| 40% to below 65% | Suspicious |
| Below 40% | Safe |

## Tech stack
Python, Streamlit, scikit-learn, pandas

## Getting started
```bash
git clone https://github.com/YOUR_USERNAME/spam-email-agent.git
cd spam-email-agent
pip install -r requirements.txt
streamlit run app.py
```

## Project structure
```
spam-email-agent/
├── agent.py          # Detection logic
├── app.py            # Streamlit interface
├── data/emails.csv   # Training examples
├── requirements.txt
└── README.md
```

## Limitations
- The dataset has only 30 hand-written examples, so it is for demonstration only.
- Rule checks are written for English.
- Corrections are lost when the session ends.

## Future improvements
- Train on a larger public dataset and report accuracy, precision and recall
- Save corrections permanently
- Check emails directly from an inbox

## Author
Praveen Kumar R, 3rd year CSE, Meenakshi College of Engineering
