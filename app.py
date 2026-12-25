
import streamlit as st

# PAGE CONFIGURATION
st.set_page_config(
    page_title="MediAssist AI",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CUSTOM CSS
st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: #F4F8FB;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #102F46;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* HERO SECTION */
.hero {
    background: linear-gradient(120deg, #103B55, #147D83);
    padding: 32px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 34px;
}

.hero p {
    color: #E2F3F3 !important;
    font-size: 16px;
}

/* FEATURE CARDS */
.stat-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E2EAF0;
    min-height: 135px;
}

.stat-card h3 {
    color: #17465B !important;
    font-size: 18px;
}

.stat-card p {
    color: #718096 !important;
    font-size: 13px;
}

/* EMERGENCY BANNER */
.emergency {
    background: #FFF2EE;
    border-left: 5px solid #E36B50;
    padding: 15px;
    border-radius: 8px;
    color: #813B2C !important;
    margin: 18px 0;
}

/* WELCOME CARD */
.welcome {
    background: white;
    border: 1px solid #E3EAF0;
    border-radius: 14px;
    padding: 20px;
    margin: 15px 0;
}

.welcome h4 {
    color: #17465B !important;
}

.welcome p {
    color: #526779 !important;
}

/* BUTTONS */
.stButton button {
    border-radius: 10px;
    border: 1px solid #DCE7ED;
}

/* CHAT MESSAGE BACKGROUND */
[data-testid="stChatMessage"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE7ED !important;
    border-radius: 12px !important;
}

/* CHAT RESPONSE TEXT */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] em {
    color: #173B50 !important;
}

/* CHAT MARKDOWN */
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {
    color: #173B50 !important;
}

/* CHAT INPUT */
[data-testid="stChatInput"] textarea {
    color: #173B50 !important;
    background-color: #FFFFFF !important;
    -webkit-text-fill-color: #173B50 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #718096 !important;
    -webkit-text-fill-color: #718096 !important;
}

/* CHAT INPUT CONTAINER */
[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
}

/* GENERAL TEXT */
.stMarkdown p {
    color: #34495E;
}

/* FOOTER */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:

    st.markdown("# 🩺 MediAssist AI")
    st.caption("Healthcare Information Assistant")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Home", "Health Chat", "About Project"]
    )

    st.divider()

    st.markdown("### Our Features")
    st.markdown("💬 Real-time chat interface")
    st.markdown("🩺 Symptom information")
    st.markdown("🚨 Emergency information")
    st.markdown("📋 Chat history")

    st.divider()

    st.caption("AI Healthcare Chatbot")
    st.caption("Academic Research Project")


# HOME PAGE
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to MediAssist AI 🩺</h1>
        <p>
        Your health matters. Get accessible general
        healthcare information through an interactive
        chatbot experience.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Your Digital Healthcare Companion")

    st.write(
        "Explore common health information and experience "
        "a conversational healthcare assistant."
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="stat-card">
            <h3>💬 Smart Chat</h3>
            <p>Interactive text-based chatbot interface.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat-card">
            <h3>🩺 Health Information</h3>
            <p>Explore information about common symptoms.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="stat-card">
            <h3>🚨 Emergency Awareness</h3>
            <p>Access important emergency guidance.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="emergency">
        <b>⚠️ Important Health Notice</b><br>
        If you experience a medical emergency, contact
        emergency services immediately. In India, call 112.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Get Started")

    if st.button("💬 Open Healthcare Chat", use_container_width=True):
        st.session_state.selected_page = "Health Chat"
        st.rerun()


# CHAT PAGE
elif page == "Health Chat":

    st.markdown("## 💬 Healthcare Chat Assistant")

    st.caption(
        "Describe your health concern or choose a sample question."
    )

    st.markdown("""
    <div class="welcome">
        <h4>👋 Hello! Welcome to MediAssist AI</h4>
        <p>
        I can demonstrate how a healthcare chatbot
        interface works. What would you like to know?
        </p>
    </div>
    """, unsafe_allow_html=True)

    # SAMPLE RESPONSES
    sample_responses = {
        "fever":
            "Fever is a rise in body temperature and can "
            "occur with infections. Monitor your temperature "
            "and seek medical advice when needed.",

        "headache":
            "Headaches can have several causes, including "
            "stress, dehydration and sleep problems. "
            "Seek medical advice if symptoms are severe.",

        "cough":
            "Cough can occur due to respiratory infections, "
            "allergies or irritation. Consult a professional "
            "if it persists or worsens.",

        "cold":
            "Common cold symptoms can include sneezing, "
            "runny nose and sore throat. Rest and maintain hydration.",

        "stomach pain":
            "Stomach pain can have various causes. "
            "Consult a healthcare professional if it is severe "
            "or persistent."
    }

    emergency_words = [
        "chest pain",
        "difficulty breathing",
        "cannot breathe",
        "severe bleeding",
        "unconscious"
    ]

    # INITIALIZE CHAT HISTORY
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! How can I help you today?"
            }
        ]

    # DISPLAY CHAT HISTORY
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # SUGGESTED QUESTIONS
    st.markdown("### 💡 Suggested Questions")

    col1, col2, col3 = st.columns(3)

    selected = None

    with col1:
        if st.button("🌡️ Fever", use_container_width=True):
            selected = "I have a fever"

    with col2:
        if st.button("🤕 Headache", use_container_width=True):
            selected = "I have a headache"

    with col3:
        if st.button("😷 Cough", use_container_width=True):
            selected = "I have a cough"

    user_input = st.chat_input("Type your health question...")

    if selected:
        user_input = selected

    # PROCESS USER MESSAGE
    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        text = user_input.lower()

        # EMERGENCY RESPONSE
        if any(word in text for word in emergency_words):

            response = (
                "⚠️ Your message mentions a potentially serious "
                "symptom. Please seek emergency medical assistance "
                "immediately. In India, call 112."
            )

        else:

            response = None

            for symptom, answer in sample_responses.items():

                if symptom in text:
                    response = answer
                    break

            if response is None:
                response = (
                    "This is a frontend demonstration. "
                    "The current prototype supports only selected "
                    "sample questions. A complete medical AI model "
                    "can be integrated in a future version."
                )

            response += (
                "\n\n*General information only. "
                "This is not a medical diagnosis.*"
            )

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        st.rerun()

    # CLEAR CHAT
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# ABOUT PAGE
elif page == "About Project":

    st.markdown("## 📋 About the Project")

    st.write(
        "AI Healthcare Chatbot is an academic research project "
        "designed to demonstrate conversational interaction "
        "for general healthcare information."
    )

    st.markdown("### Project Objectives")

    objectives = [
        "Provide an interactive healthcare chatbot interface.",
        "Demonstrate real-time text-based communication.",
        "Present general symptom-related information.",
        "Create an interface that can support future NLP integration.",
        "Improve accessibility to general health information."
    ]

    for objective in objectives:
        st.markdown(f"✓ {objective}")

    st.markdown("### Technologies")

    st.write("🐍 Python")
    st.write("🌐 Streamlit")
    st.write("🎨 Custom CSS")
    st.write("🧠 NLP – planned integration")

    st.markdown("### Project Information")

    st.write("**Project:** AI Healthcare Chatbot")
    st.write("**Developer:** I. Pavani")
    st.write("**Department:** Computer Science and Engineering")
    st.write(
        "**Institution:** Vignan's Institute of Management "
        "and Technology for Women"
    )


# FOOTER
st.divider()

st.markdown(
    "<center><b>🩺 MediAssist AI</b><br>"
    "AI Healthcare Chatbot | Academic Research Project<br>"
    "<small>For educational purposes only. "
    "Not a substitute for professional medical advice.</small>"
    "</center>",
    unsafe_allow_html=True
)
