import streamlit as st

# --- Page Setup ---
st.set_page_config(page_title="💛 Check-in for Denice 💛", page_icon="🦋", layout="centered")

# --- CSS Styling ---
st.markdown("""
<style>
.stApp {
    background-color: #FFDAB9; /* Solid peach background */
    color: #001f4d;
    font-family: 'Comic Sans MS', cursive;
    overflow: hidden;
}
.big-title {
    font-size: 38px !important;
    font-weight: bold;
    text-align: center;
    color: #001f4d;
    margin-bottom: 25px;
}
.panel {
    font-size: 20px;
    padding: 25px;
    border-radius: 25px;
    background-color: rgba(255, 255, 255, 0.97);
    color: #001f4d;
    text-align: center;
    box-shadow: 2px 6px 12px rgba(0,0,0,0.15);
    margin: 25px auto;
    max-width: 750px;
    line-height: 1.6;
    opacity: 0;
    animation: fadeIn 1.2s forwards;
}
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}
.button {
    display: inline-block;
    background-color: #ffb6b9;
    color: #001f4d;
    border: none;
    padding: 12px 30px;
    font-size: 18px;
    border-radius: 12px;
    cursor: pointer;
    margin: 10px;
    transition: all 0.2s ease-in-out;
}
.button:hover {
    background-color: #ffc3a0;
    transform: scale(1.05);
}
.bear-img {
    display: flex;
    justify-content: center;
    margin-top: 40px;
}
.butterfly {
    position: fixed;
    top: 10%;
    left: -100px;
    width: 80px;
    z-index: 9999;
    animation: flyAcross 20s linear infinite;
}
@keyframes flyAcross {
    0% { left: -120px; top: 15%; transform: rotate(10deg); }
    25% { top: 25%; transform: rotate(-10deg); }
    50% { top: 10%; transform: rotate(15deg); }
    75% { top: 30%; transform: rotate(-15deg); }
    100% { left: 110%; top: 15%; transform: rotate(10deg); }
}
</style>

<!-- Flying Butterfly -->
<img class="butterfly" src="https://cdn-icons-png.flaticon.com/512/616/616408.png">
""", unsafe_allow_html=True)

# --- Title ---
st.markdown('<div class="big-title">💛🦋 Check-in with Denice 🦋💛</div>', unsafe_allow_html=True)

# --- Initialize session state ---
if 'step' not in st.session_state:
    st.session_state.step = 1
if 'emotion_index' not in st.session_state:
    st.session_state.emotion_index = 0
if 'show_emotion_message' not in st.session_state:
    st.session_state.show_emotion_message = False

# --- Emotion Data ---
emotions = [
    ("😊 Happy", "Yan ang gusto ko, dapat laging ganyan ha hehe 💛🦋"),
    ("😢 Sad", "Aww kawawa ka naman po 😢 Chat mo me kung gusto mo mag ice cream or need mo ng rant buddy ha. Always available basta ikaw madam 🍦💛"),
    ("😰 Stressed", "Oki lang yan 😰 Sabi nga nila, diamonds form under pressure hehe 💎 Chat mo lang ako kapag hindi na keri, deal? 💛🦋"),
    ("😴 Tired", "Pahinga po please lang 😴 Will beg in all fours mag pahinga kalang 🙏💛"),
    ("😡 Angry", "Sino ba umaway sayo 😡 Bugbugin nga yan hmphhhh! Pero chill lang ha, I got you 🫂💛")
]

# --- Step 1: Hi Denice ---
if st.session_state.step == 1:
    st.markdown("""
    <div class="panel">
        Hi Denice! 🦋<br><br>
        I know that you're having a hard time now, but I just want you to know that I'm always here if you need anything. 💛
    </div>
    """, unsafe_allow_html=True)

    if st.button("Next 💛"):
        st.session_state.step = 2
        st.rerun()

# --- Step 2: Emotions ---
elif st.session_state.step == 2:
    if not st.session_state.show_emotion_message:
        st.markdown('<div class="panel">How are you feeling right now? 🦋</div>', unsafe_allow_html=True)

        # Organized grid for emotions
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("😊 Happy"):
                st.session_state.emotion_index = 0
                st.session_state.show_emotion_message = True
                st.rerun()
        with col2:
            if st.button("😢 Sad"):
                st.session_state.emotion_index = 1
                st.session_state.show_emotion_message = True
                st.rerun()
        with col3:
            if st.button("😰 Stressed"):
                st.session_state.emotion_index = 2
                st.session_state.show_emotion_message = True
                st.rerun()

        col4, col5, _ = st.columns(3)
        with col4:
            if st.button("😴 Tired"):
                st.session_state.emotion_index = 3
                st.session_state.show_emotion_message = True
                st.rerun()
        with col5:
            if st.button("😡 Angry"):
                st.session_state.emotion_index = 4
                st.session_state.show_emotion_message = True
                st.rerun()

    else:
        # Show selected emotion message with fade animation
        emotion, message = emotions[st.session_state.emotion_index]
        st.markdown(f"""
        <div class="panel">
            <h2>{emotion}</h2>
            <p>{message}</p>
        </div>
        """, unsafe_allow_html=True)

        colA, colB = st.columns(2)
        with colA:
            if st.button("⬅️ Back"):
                st.session_state.show_emotion_message = False
                st.rerun()
        with colB:
            if st.session_state.emotion_index < len(emotions) - 1:
                if st.button("Next Emotion 💛"):
                    st.session_state.emotion_index += 1
                    st.rerun()
            else:
                if st.button("Go to Closing 💌"):
                    st.session_state.step = 3
                    st.session_state.show_emotion_message = False
                    st.rerun()

# --- Step 3: Closing Letter ---
elif st.session_state.step == 3:
    st.markdown("""
    <div class="panel">
        Hi po 😅<br><br>
        Siguro you're kinda shocked rn ahahaha pero yah nag pa help ako sa tito ko gumawa neto. It's kinda sloppy pa eh 😭.<br><br>
        Pero yun nga, I just want to remind you na you don't have to distance yourself kapag may prob ka or kapag may nangyari ha. 
        I know naman na nasanay ka sa ganon pero please Denice, let me help minsan 😔. 
        I can't see you struggling on your own :&lt;
    </div>
    """, unsafe_allow_html=True)

    if st.button("Back 💛"):
        st.session_state.step = 2
        st.session_state.emotion_index = 0
        st.session_state.show_emotion_message = False
        st.rerun()

# --- Cute Bear Decoration ---
st.markdown("""
<div class="bear-img">
    <img src="https://cdn-icons-png.flaticon.com/512/616/616408.png" width="150">
</div>
""", unsafe_allow_html=True)
