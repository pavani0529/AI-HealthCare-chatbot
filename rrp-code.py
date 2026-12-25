
import streamlit as st
import re
from datetime import datetime

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Healthcare Chatbot",
    page_icon="🩺",
    layout="centered"
)

st.title("🩺 AI Healthcare Assistant")
st.write("Your virtual health information assistant")
st.caption("Ask questions about common symptoms and general health information.")

# --------------------------------
# 2. MEDICAL KNOWLEDGE BASE
# --------------------------------

medical_data = {
    "fever": (
        "Fever can occur with infections and other conditions. "
        "Monitor your temperature, drink fluids and rest. "
        "Seek medical advice if it persists, worsens or concerns you."
    ),

    "cough": (
        "Cough can have several causes, including respiratory infections "
        "and allergies. Stay hydrated and rest. Consult a healthcare "
        "professional if it persists or becomes severe."
    ),

    "headache": (
        "Headaches may be associated with dehydration, stress, "
        "sleep problems or other conditions. Rest and maintain hydration. "
        "Seek medical advice if headaches are recurring or worsening."
    ),

    "cold": (
        "Common cold symptoms may include a runny nose, sneezing "
        "and sore throat. Rest and drink sufficient fluids."
    ),

    "sore throat": (
        "A sore throat can occur due to infections or irritation. "
        "Drink fluids and consider seeking medical advice if symptoms "
        "are severe or persistent."
    ),

    "stomach pain": (
        "Stomach pain can have many possible causes. Its location, "
        "severity and duration matter. Consult a doctor if it persists "
        "or worsens."
    ),

    "vomiting": (
        "Vomiting can lead to dehydration. Try small, frequent sips "
        "of fluids if you can keep them down. Seek medical help if "
        "you cannot retain fluids or have severe symptoms."
    ),

    "diarrhea": (
        "Diarrhea can cause dehydration. Oral rehydration solution "
        "(ORS) may help replace lost fluids. Seek medical advice "
        "if symptoms are severe or persistent."
    ),

    "fatigue": (
        "Fatigue may be related to sleep, stress, infections or other "
        "health conditions. Maintain a regular sleep schedule and "
        "consult a doctor if it continues."
    ),

    "back pain": (
        "Back pain may have several causes, including muscle strain. "
        "Avoid activities that worsen it and seek medical advice "
        "if it persists or becomes severe."
    )
}

# --------------------------------
# 3. EMERGENCY SYMPTOM DETECTION
# --------------------------------

emergency_keywords = [
    "chest pain",
    "difficulty breathing",
    "can't breathe",
    "cannot breathe",
    "severe bleeding",
    "unconscious",
    "not responding",
    "stroke",
    "seizure",
    "suicidal",
    "want to kill myself",
    "severe allergic reaction"
]

# --------------------------------
# 4. NLP TEXT PREPROCESSING
# --------------------------------

def preprocess_text(text):

    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# --------------------------------
# 5. SYMPTOM IDENTIFICATION
# --------------------------------

def identify_symptom(user_input):

    text = preprocess_text(user_input)

    # Match longer symptom phrases first
    symptoms = sorted(
        medical_data.keys(),
        key=len,
        reverse=True
    )

    for symptom in symptoms:

        if symptom in text:
            return symptom

    return None


# --------------------------------
# 6. CHATBOT RESPONSE GENERATION
# --------------------------------

def get_response(user_input):

    text = preprocess_text(user_input)

    if not text:
        return "Please enter a health-related question."

    # Emergency detection
    for keyword in emergency_keywords:

        if keyword in text:

            return (
                "⚠️ EMERGENCY ALERT\n\n"
                "Your message mentions a potentially serious symptom. "
                "Please seek emergency medical assistance immediately. "
                "Do not wait for a chatbot response. "
                "In India, call 112 for emergency assistance."
            )

    # Greeting
    if any(word in text.split() for word in
           ["hello", "hi", "hey"]):

        return (
            "Hello! Welcome to the AI Healthcare Assistant. "
            "How can I help you today?"
        )

    # General questions
    if "thank" in text:

        return "You're welcome! Take care of your health."

    if any(word in text.split() for word in ["bye", "goodbye", "exit"]):

        return "Goodbye! Take care and consult a doctor whenever needed."

    # Identify symptom
    symptom = identify_symptom(text)

    if symptom:

        return (
            "Possible symptom identified: "
            + symptom.title()
            + "\n\n"
            + medical_data[symptom]
            + "\n\nNote: This information is not a medical diagnosis."
        )

    # Unknown query
    return (
        "I'm unable to identify the health concern from your message. "
        "Could you describe your symptoms in more detail? "
        "For an accurate assessment, please consult a qualified doctor."
    )


# --------------------------------
# 7. CHAT HISTORY
# --------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! I'm your AI Healthcare Assistant. "
                "Please describe your symptoms or ask a health question."
            )
        }
    ]


# Display previous messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# --------------------------------
# 8. REAL-TIME USER INTERACTION
# --------------------------------

user_input = st.chat_input(
    "Describe your symptoms here..."
)

if user_input:

    # Display user message

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):

        st.markdown(user_input)

    # Generate chatbot response

    response = get_response(user_input)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):

        st.markdown(response)


# --------------------------------
# 9. SIDEBAR
# --------------------------------

with st.sidebar:

    st.header("About the System")

    st.write(
        "This AI healthcare chatbot provides "
        "general health information using "
        "basic NLP and symptom identification."
    )

    st.subheader("Available Features")

    st.write("✓ Real-time chat")
    st.write("✓ Symptom identification")
    st.write("✓ Medical information")
    st.write("✓ Emergency keyword alerts")
    st.write("✓ Conversation history")

    if st.button("Clear Chat"):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.caption(
        "Disclaimer: This chatbot is an educational "
        "research prototype, not a diagnostic system."
    )
