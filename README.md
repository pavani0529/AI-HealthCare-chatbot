<div align="center">
🩺 AI Healthcare Chatbot
An Interactive Healthcare Information & Symptom Assistance Prototype
Making basic health information easier to explore through a simple conversational interface.
<br/>
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Project](https://img.shields.io/badge/Project-Academic-0F766E?style=for-the-badge)
</div>
---
✨ Project at a glance
AI Healthcare Chatbot is a Python-based web application built with Streamlit. It provides a conversational way to explore general information about a limited set of common symptoms.
The current version is an educational, rule-based prototype. It checks user messages for supported symptom and emergency-related keywords, then displays a predefined informational response or a fallback message.
> **Important:** This prototype does not diagnose conditions, prescribe treatment, or replace advice from a qualified healthcare professional.
🖥️ Application preview
The repository includes two application views: the home page and a sample chatbot response.
Home page	Chatbot response
![Home page](screenshots/home-dashboard.png)	![Chatbot response](screenshots/chat-response.png)
If an image does not appear, confirm that the matching image file is uploaded to the `screenshots/` folder with the exact filename shown above.
🎯 Project objectives
Build a clear, user-friendly healthcare chatbot interface.
Accept health-related questions through a text-based chat.
Recognize selected symptom keywords and show relevant general information.
Detect selected emergency-related keywords and display urgent-care guidance.
Demonstrate the basic workflow of a conversational application.
Provide a foundation for future improvements in language understanding and accessibility.
🚀 Current features
Feature	What it does
Home dashboard	Introduces the application and its purpose.
Health chat	Lets users enter health-related questions.
Symptom information	Displays predefined information for supported topics.
Emergency awareness	Checks selected emergency-related keywords and displays urgent guidance.
Suggested questions	Offers quick prompts for supported topics.
Conversation history	Keeps messages in the current Streamlit session.
Clear chat	Clears the current conversation.
About section	Presents project information and objectives.
⚙️ How it works
The application follows a lightweight keyword-matching workflow:
```text
          USER
            |
            v
    STREAMLIT INTERFACE
            |
            v
       USER MESSAGE
            |
            v
    TEXT NORMALIZATION
       (lowercase)
            |
            v
   EMERGENCY KEYWORD CHECK
            |
       +----+----+
       |         |
    Detected  Not detected
       |         |
       v         v
  EMERGENCY   SYMPTOM KEYWORD
  GUIDANCE        CHECK
                   |
                   v
            MATCHING RESPONSE
                   |
             +-----+-----+
             |           |
          Match       No match
             |           |
             v           v
       INFORMATION    FALLBACK
        RESPONSE      RESPONSE
             |           |
             +-----+-----+
                   |
                   v
             DISPLAY TO USER
```
🧰 Technology stack
Technology	Role
Python	Core programming language and application logic
Streamlit	Web interface and interactive chat experience
Custom CSS	Healthcare-themed interface styling
Keyword matching	Identifies supported symptom and emergency terms
Python dictionaries	Holds predefined response information
Streamlit Session State	Maintains conversation messages during the current session
Git & GitHub	Version control and project hosting
Implementation scope: The current prototype uses keyword matching and predefined responses. A trained NLP model, external medical API, and database-backed chat history are not part of this version.
📁 Project structure
```text
AI-Healthcare-Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
├── rrp-code.py
├── ppt-rrp-23UP1A0584.pdf
├── rrp- documentation .pdf
│
└── screenshots/
    ├── home-dashboard.png
    └── chat-response.png
```
💻 Run locally
1. Clone the repository
```bash
git clone https://github.com/pavani0529/AI-Healthcare-Chatbot.git
```
2. Open the project folder
```bash
cd AI-Healthcare-Chatbot
```
3. Create and activate a virtual environment
Windows PowerShell
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```
4. Install dependencies
```bash
python -m pip install -r requirements.txt
```
5. Launch the application
```bash
streamlit run app.py
```
Open the local address shown in the terminal. Streamlit commonly uses:
```text
http://localhost:8501
```
To stop the application, press `Ctrl + C` in the terminal.
🧪 Example interactions
The prototype is designed to respond to supported topics such as:
Example input	Expected behaviour
`I have a fever`	Displays predefined general fever information.
`I have a headache`	Displays predefined general headache information.
`I have a cough`	Displays predefined general cough information.
`I have a cold`	Displays predefined common-cold information.
`I have stomach pain`	Displays predefined stomach-pain information.
An unsupported question	Displays a fallback message.
Selected emergency-related wording	Displays an emergency guidance message.
The exact response depends on the keywords supported by the current application code.
🔭 Potential future enhancements
These are ideas for future development, not features claimed to be implemented:
Improved natural-language understanding using an appropriately evaluated NLP model.
A carefully reviewed medical information source.
Better handling of follow-up questions and conversational context.
Multilingual interaction, including English and Telugu.
Optional voice input and text-to-speech accessibility.
Expanded test coverage for supported and unsupported inputs.
Privacy-conscious data handling if persistent storage is introduced.
🔐 Privacy, safety & responsible use
The current prototype does not require user accounts.
It does not provide database-backed storage of personal medical records.
Avoid entering personal, identifying, or sensitive health information.
Keyword-based emergency detection is limited and may miss urgent situations.
Medical disclaimer: This project is intended for educational demonstration only. It is not a medical device and must not be used to diagnose, treat, or make decisions about a health condition. It does not replace professional medical advice. If you believe someone may be experiencing an emergency, contact local emergency services promptly.
🎓 Project information
Field	Details
Project	AI Healthcare Chatbot
Domain	Artificial Intelligence / Healthcare Technology
Language	Python
Framework	Streamlit
Project type	Academic prototype
📚 References & further reading
Streamlit Documentation
World Health Organization
Centers for Disease Control and Prevention
---
<div align="center">
Built with Python & Streamlit
An academic prototype exploring conversational interfaces for general healthcare information.
</div>
