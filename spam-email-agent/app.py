import html, re
import streamlit as st
from agent import SpamAgent

st.set_page_config(page_title="MailGuard agent", page_icon="📮")
st.markdown("""<style>
.airmail{height:10px;background:repeating-linear-gradient(135deg,#d7263d 0 18px,transparent 18px 30px,#1b4fd8 30px 48px,transparent 48px 60px)}
.stamp{display:inline-block;transform:rotate(-6deg);border:5px double;border-radius:8px;padding:6px 22px;font:800 2.4rem Georgia,serif;margin:14px 0;animation:hit .3s ease-out}
@keyframes hit{from{transform:scale(2) rotate(-6deg);opacity:0}}
@media (prefers-reduced-motion:reduce){.stamp{animation:none}}
.letter{border:1px solid #8886;padding:16px;white-space:pre-wrap;border-radius:4px}
.letter mark{background:#ffd23f;color:#111}
</style><div class="airmail"></div>""", unsafe_allow_html=True)

st.title("📮 MailGuard")
st.write("Paste an email. I'll check it, stamp it and tell you what to do.")

if "agent" not in st.session_state:
    st.session_state.agent = SpamAgent()
    st.session_state.history = []
    st.session_state.result = None
agent = st.session_state.agent

SAMPLES = {
    "Prize scam": "URGENT!! You have WON a $5000 cash prize. Click here to claim: http://bit.ly/x9k",
    "Fake bank": "Your account is locked. Verify your account and send your OTP within 24 hours: http://192.168.4.2/login",
    "Class notice": "Hi all, the compiler design lab is moved to Friday 2 pm. Please bring your record notebooks.",
}
for col, (name, body) in zip(st.columns(3), SAMPLES.items()):
    if col.button(name, width="stretch"):
        st.session_state.email = body
        st.session_state.result = None

email = st.text_area("Email text", key="email", height=160, placeholder="Subject and message…")

if st.button("Check email", type="primary"):
    if email.strip():
        r = agent.analyze(email)
        st.session_state.result = (email, r)
        st.session_state.history.append({"Verdict": r["verdict"], "Risk": f"{r['score']:.0%}", "Email": email[:60]})
    else:
        st.warning("Paste some email text first.")

if st.session_state.result:
    text, r = st.session_state.result
    color = {"SPAM": "#d7263d", "SUSPICIOUS": "#c77700", "SAFE": "#1f8a55"}[r["verdict"]]
    st.markdown(f'<div class="stamp" style="color:{color}">{r["verdict"]}</div>', unsafe_allow_html=True)
    st.progress(r["score"], text=f"Risk score {r['score']:.0%}")
    st.info(r["action"])

    st.subheader("Why I decided this")
    st.write(f"The trained model puts the spam probability at {r['ml']:.0%}.")
    for flag in r["flags"] or ["No rule-based warning signs found"]:
        st.write("• " + flag)
    marked = html.escape(text)
    if r["words"]:
        pattern = "|".join(re.escape(html.escape(w)) for w in sorted(set(r["words"]), key=len, reverse=True))
        marked = re.sub(pattern, lambda m: f"<mark>{m.group(0)}</mark>", marked)
    st.markdown(f'<div class="letter">{marked}</div>', unsafe_allow_html=True)

    st.write("Got it wrong? Teach me:")
    a, b = st.columns(2)
    for col, label, title in ((a, "spam", "This is spam"), (b, "ham", "This is safe")):
        if col.button(title, width="stretch"):
            agent.learn(text, label)
            st.success("Learned. Check the email again to see the new score.")

if st.session_state.history:
    with st.expander("Checked this session"):
        st.dataframe(st.session_state.history, width="stretch")
