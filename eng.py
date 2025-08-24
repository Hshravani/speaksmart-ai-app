import streamlit as st
import speech_recognition as sr
import pyttsx3
import difflib
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

st.set_page_config(page_title="SpeakSmart", page_icon="🗣️")

# ---------------------
# 📌 Load or create history
try:
    df_history = pd.read_csv('history.csv')
except:
    df_history = pd.DataFrame(columns=['Date', 'Expected', 'Spoken', 'Score'])

# ---------------------
# 🏠 Home
st.title("🗣️ SpeakSmart – AI English Practice App")
st.markdown("Welcome to SpeakSmart! Practice pronunciation, conversations, and vocabulary with AI-powered feedback. 🌿")

# 🔥 Streak tracker
unique_dates = df_history['Date'].drop_duplicates().sort_values()
streak = 0
try:
    streak = 1
    for i in range(len(unique_dates)-1, 0, -1):
        d1 = datetime.strptime(unique_dates.iloc[i], '%Y-%m-%d')
        d0 = datetime.strptime(unique_dates.iloc[i-1], '%Y-%m-%d')
        if (d1 - d0).days == 1:
            streak += 1
        else:
            break
except:
    pass
st.info(f"🔥 Your current practice streak: {streak} days")

# 🏆 Badges
st.subheader("🏆 Achievements & Badges")
if streak >= 3:
    st.success("🔥 **3-Day Streak!** Keep going!")
total_attempts = len(df_history)
if total_attempts >= 10:
    st.success("🎉 **Practice Enthusiast!** You completed 10+ practice attempts!")

# ---------------------
# ✅ Tabs for modules
tabs = st.tabs(["🔤 Word Practice", "🧠 Conversations", "📖 Vocabulary", "📊 Dashboard"])

# ---------------------
# 🔤 Word Practice
with tabs[0]:
    st.header("🔤 Word-to-Word Pronunciation")
    word_list = ["hello", "welcome", "computer", "python", "streamlit"]
    word = st.selectbox("Choose a word:", word_list)

    if st.button("🔊 Listen"):
        engine = pyttsx3.init()
        engine.say(word)
        engine.runAndWait()

    if st.button("🎤 Speak & Score"):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            st.info("Listening...")
            audio = recognizer.listen(source)
        try:
            spoken = recognizer.recognize_google(audio)
            st.success(f"You said: {spoken}")
            score = round(difflib.SequenceMatcher(None, spoken.lower(), word.lower()).ratio()*100,2)
            st.write(f"Score: {score}%")
            today = datetime.today().strftime('%Y-%m-%d')
            df_history.loc[len(df_history)] = [today, word, spoken, score]
            df_history.to_csv('history.csv', index=False)
        except:
            st.error("Couldn't process audio.")

# ---------------------
# 🧠 Conversations
with tabs[1]:
    st.header("🧠 Daily Simple Conversations")
    dialogues = {
        "At a restaurant": [{"A":"I'd like pasta.","B":"Anything to drink?"},
                            {"A":"Just water, please.","B":"Okay, coming soon."}],
        "Asking directions": [{"A":"How to get to bus stop?","B":"Go straight then left."},
                              {"A":"Thanks!","B":"You're welcome."}]
    }
    topic = st.selectbox("Choose topic:", list(dialogues.keys()))
    role = st.radio("Choose your role:", ["A","B"])
    ai_role = "B" if role=="A" else "A"

    for turn in dialogues[topic]:
        ai_line = turn[ai_role]
        st.text(f"AI ({ai_role}): {ai_line}")
        if st.button(f"🔊 Play: {ai_line}"):
            engine = pyttsx3.init()
            engine.say(ai_line)
            engine.runAndWait()

        user_line = turn[role]
        if st.button(f"🎤 Speak & Score: '{user_line[:10]}...'"):
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                st.info("Listening...")
                audio = recognizer.listen(source)
            try:
                spoken = recognizer.recognize_google(audio)
                score = round(difflib.SequenceMatcher(None, spoken.lower(), user_line.lower()).ratio()*100,2)
                st.success(f"Score: {score}%")
                today = datetime.today().strftime('%Y-%m-%d')
                df_history.loc[len(df_history)] = [today, user_line, spoken, score]
                df_history.to_csv('history.csv', index=False)
            except:
                st.error("Couldn't process audio.")

# ---------------------
# 📖 Vocabulary
with tabs[2]:
    st.header("📖 Vocabulary by Themes")
    vocab = {"Food":["pizza","salad"], "Travel":["ticket","hotel"], "Emotions":["happy","sad"]}
    theme = st.selectbox("Choose theme:", list(vocab.keys()))
    for w in vocab[theme]:
        cols = st.columns(2)
        if cols[0].button(f"🔊 {w}"):
            engine = pyttsx3.init()
            engine.say(w)
            engine.runAndWait()
        if cols[1].button(f"🎤 Speak & Score: {w}"):
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                st.info("Listening...")
                audio = recognizer.listen(source)
            try:
                spoken = recognizer.recognize_google(audio)
                score = round(difflib.SequenceMatcher(None, spoken.lower(), w.lower()).ratio()*100,2)
                st.success(f"Score: {score}%")
                today = datetime.today().strftime('%Y-%m-%d')
                df_history.loc[len(df_history)] = [today, w, spoken, score]
                df_history.to_csv('history.csv', index=False)
            except:
                st.error("Couldn't process audio.")

# ---------------------
# 📊 Dashboard
with tabs[3]:
    st.header("📊 Your Progress")
    if len(df_history):
        avg = round(df_history['Score'].mean(),2)
        st.metric("⭐ Average Score",f"{avg}%")
        st.metric("Total Attempts",len(df_history))
        fig, ax = plt.subplots()
        df_history['Score'].plot(ax=ax, color='green', marker='o')
        ax.set_ylabel("Score")
        ax.set_xlabel("Attempt")
        st.pyplot(fig)
    else:
        st.info("Practice to see dashboard!")

# ---------------------
st.markdown("---")
st.caption("📱 App by H Shravani – 2025")
