🩺 AI Healthcare Chatbot
An Interactive Healthcare Information and Symptom Assistance System
A Python-based conversational healthcare application built with Streamlit. The project demonstrates how users can interact with a chatbot to access general information about selected common symptoms through a simple web interface.
> **Project status:** The current version is an educational, rule-based prototype. It uses predefined symptom keywords and responses; advanced NLP models and external medical knowledge-base integrations are proposed future enhancements, not currently implemented.
---
📌 Project Overview
The AI Healthcare Chatbot is designed to provide users with access to general healthcare information through text-based interactions.
Users can enter questions or select suggested topics. The application checks the input for selected emergency-related keywords and supported symptom terms, then displays an appropriate predefined response.
The application is developed using Python and Streamlit, with custom CSS for a modern, responsive healthcare-themed interface.
The chatbot is intended for educational demonstration only. It does not diagnose medical conditions or replace professional medical advice.
---
🎯 Objectives
Develop an interactive healthcare chatbot interface.
Provide responses to selected health-related queries.
Identify supported symptom keywords in user messages.
Present general information about common symptoms.
Display emergency guidance when selected emergency keywords are detected.
Maintain conversation messages during the current application session.
Create a foundation for future NLP and AI integration.
---
✨ Key Features
Feature	Description
Home Dashboard	Displays the project introduction and main features.
Health Chat	Provides an interactive text-based chatbot interface.
Symptom Information	Shows predefined general information for supported topics.
Emergency Awareness	Checks for selected emergency-related keywords and displays urgent guidance.
Suggested Questions	Provides quick prompts for topics such as fever, headache, and cough.
Conversation History	Displays messages stored during the current Streamlit session.
Clear Chat	Allows users to clear the current conversation.
About Project	Displays project objectives, technologies, and academic information.
Custom Interface	Uses a navy-blue and teal healthcare theme with styled cards and chat messages.
---
🏗️ System Architecture
The application follows a simple Streamlit interface and rule-based response workflow.
User Interface Layer: Displays the dashboard, navigation, and chat interface using Streamlit.
Input Processing Layer: Converts user input to lowercase for matching.
Emergency Detection Module: Checks whether the message contains selected emergency-related keywords.
Symptom Identification Module: Checks the message for supported symptom keywords.
Predefined Response Collection: Stores general informational responses for supported topics.
Response Generation Module: Selects an emergency message, a matching symptom response, or a fallback response.
Conversation Management: Stores and displays messages using Streamlit session state.
System Workflow
```text
             USER
               |
               v
       STREAMLIT INTERFACE
               |
               v
          USER INPUT
               |
               v
       INPUT NORMALIZATION
          (lowercase)
               |
               v
      EMERGENCY KEYWORD CHECK
               |
         +-----+-----+
         |           |
      Detected    Not detected
         |           |
         v           v
   EMERGENCY      SYMPTOM KEYWORD
    GUIDANCE          CHECK
                       |
                       v
                PREDEFINED RESPONSE
                       |
              +--------+--------+
              |                 |
          Match found       No match
              |                 |
              v                 v
       SYMPTOM RESPONSE    FALLBACK RESPONSE
              |                 |
              +--------+--------+
                       |
                       v
               DISPLAY RESPONSE
                       |
                       v
                  USER
```
---
🛠️ Technologies Used
Technology	Purpose
Python	Main programming language and application logic.
Streamlit	Creates the interactive web application.
Custom CSS	Styles the dashboard, cards, buttons, and chat interface.
Python Dictionaries	Stores supported symptom information and responses.
Keyword Matching	Identifies selected symptoms and emergency terms.
Streamlit Session State	Maintains chat messages during the current session.
Visual Studio Code	Development environment.
Git and GitHub	Version control and source-code hosting.
Implementation note: The current code uses basic text normalization and keyword matching. It does not yet implement a trained NLP model, BERT/BioBERT, a database, or an external medical API.
---
💻 System Requirements
Hardware Requirements
Processor: Intel Core i3 or equivalent and above.
RAM: 4 GB minimum recommended.
Storage: At least 500 MB of free space.
Internet connection: Required for installing dependencies and accessing GitHub.
Software Requirements
Windows 10/11, Linux, or macOS.
Python 3.9 or above.
Visual Studio Code or another Python IDE.
Streamlit.
A modern web browser such as Chrome, Edge, or Firefox.
Git for version control.
---
📂 Project Structure
```text
AI-Healthcare-Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
└── screenshots/
    ├── home-dashboard.png
    ├── health-chat.png
    └── about-project.png
```
File Descriptions
`app.py` – Main Streamlit application, including navigation, dashboard UI, symptom keyword matching, emergency keyword checks, predefined responses, and chat history.
`requirements.txt` – Lists the Python packages required to run the application.
`README.md` – Project documentation and setup instructions.
`screenshots/` – Contains screenshots of the application interface. Add your actual screenshots to this folder.
---
⚙️ Installation and Setup
Follow these steps to run the project locally.
Step 1: Clone the Repository
Replace `YOUR-USERNAME` with your GitHub username.
```bash
git clone https://github.com/YOUR-USERNAME/AI-Healthcare-Chatbot.git
```
Step 2: Navigate to the Project Directory
```bash
cd AI-Healthcare-Chatbot
```
Step 3: Create a Virtual Environment
```bash
python -m venv venv
```
Activate it on Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```
If you use Windows Command Prompt:
```cmd
venv\Scripts\activate
```
On macOS or Linux:
```bash
source venv/bin/activate
```
Step 4: Install Dependencies
```bash
python -m pip install -r requirements.txt
```
Step 5: Run the Application
```bash
streamlit run app.py
```
Step 6: Open the Application
Streamlit normally opens the application in your default browser.
You can also visit:
```text
http://localhost:8501
```
To stop the application, press `Ctrl + C` in the terminal.
---
📦 Dependencies
Create a file named `requirements.txt` in the project root:
```text
streamlit
```
The current application uses Python standard-library functionality for its basic text handling. No separate installation is required for those built-in modules.
---
🧪 Sample Test Cases
The current prototype supports the following kinds of interactions:
Test Input	Expected Behaviour
`I have a fever`	Displays general fever information.
`I have a headache`	Displays general headache information.
`I have a cough`	Displays general cough information.
`I have a cold`	Displays general common-cold information.
`I have stomach pain`	Displays general stomach-pain information.
`I have chest pain`	Displays an emergency guidance message.
`I have difficulty breathing`	Displays an emergency guidance message.
An unsupported question	Displays a message explaining the prototype's supported topics.
The current implementation does not include dedicated greeting, thank-you, or goodbye intent handling unless those behaviours are added to the code.
---
📊 Advantages
Simple and user-friendly web interface.
Runs locally in a web browser.
Provides immediate responses for supported topics.
Demonstrates a basic conversational application workflow.
Includes selected emergency keyword alerts.
Can be extended with more topics and improved language processing.
Uses Streamlit for quick development and deployment.
---
⚠️ Limitations
Supports only a predefined set of symptom keywords.
Uses basic keyword matching rather than advanced medical NLP.
Does not provide medical diagnosis or treatment recommendations.
Uses predefined local responses rather than a live medical knowledge base.
Does not connect to hospital databases or Electronic Health Records.
Does not currently provide persistent database-backed chat history.
Emergency detection is limited to selected keywords and cannot identify every emergency.
---
🚀 Future Enhancements
The following are proposed improvements and are not claimed as implemented in the current version.
Advanced NLP Integration: Explore suitable language models, such as BERT or BioBERT, for improved understanding of healthcare-related language.
Verified Medical Knowledge Base: Integrate carefully reviewed information from trusted sources such as the WHO and CDC.
Context-Aware Conversations: Support follow-up questions using conversation context.
Multilingual Support: Add English, Telugu, and other regional languages.
Database Integration: Add secure storage for settings, feedback, or chat history where appropriate.
Voice Interaction: Explore speech-to-text and text-to-speech functionality.
Healthcare Service Integration: Investigate safe integrations for finding healthcare services or appointment information.
Evaluation and Testing: Assess response coverage, usability, reliability, and safety.
---
🔒 Privacy and Security
The current prototype does not require user accounts and does not include database storage for personal medical records.
Users should avoid entering personal, identifying, or sensitive medical information into this demonstration.
If the project is expanded to handle real patient information, it will require appropriate security design, authentication, access controls, encryption, informed consent, data minimization, and compliance with applicable privacy and healthcare requirements.
---
🩺 Medical Disclaimer
This project is developed for educational and academic research purposes only.
The chatbot provides limited general healthcare information. It is not intended to replace professional medical advice, diagnosis, or treatment.
Do not use this application to make medical decisions or delay seeking care. If you think you may be experiencing a medical emergency, contact emergency services immediately. In India, call 112.
---
🎓 Academic Project Information
Project Title: AI Healthcare Chatbot
Project Domain: Artificial Intelligence / Healthcare Technology
Programming Language: Python
Framework: Streamlit
Developed By: I. Pavani
Department: Computer Science and Engineering
Institution: Vignan's Institute of Management and Technology for Women, Ghatkesar, Telangana
Project Guide: Mrs. B. Ramyasri, Assistant Professor, Department of Computer Science and Engineering
---
📚 References
Bickmore, T., & Giorgino, T. (2006). Health dialog systems for patients and consumers. Journal of Biomedical Informatics, 39(5), 556–571.
Montenegro, J. L. Z., da Costa, C. A., & da Rosa Righi, R. (2019). Survey of conversational agents in health. Expert Systems with Applications, 129, 56–67.
World Health Organization (WHO)
Centers for Disease Control and Prevention (CDC)
---
🤝 Contributing
Suggestions and improvements are welcome.
Fork the repository.
Create a feature branch.
Make your changes.
Test the application.
Submit a pull request describing your changes.
---
📄 License
This project is intended for educational and academic purposes.
If you choose to distribute it under the MIT License, add a `LICENSE` file containing the official MIT License text and the appropriate copyright information. Until that file is added, do not describe the repository as already licensed under MIT.
---
Developed with Python and Streamlit | AI Healthcare Chatbot Academic Project
