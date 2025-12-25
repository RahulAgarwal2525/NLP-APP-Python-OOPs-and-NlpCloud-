# NLP Cloud Desktop Assistant

A robust, Python-based desktop application that interfaces seamlessly with the [NLP Cloud API](https://nlpcloud.com/). This tool provides a modern Graphical User Interface (GUI) for developers and data enthusiasts to perform advanced Natural Language Processing tasks—specifically Sentiment Analysis and Named Entity Recognition (NER)—without needing to write scripts for every request.

![Project Status](https://img.shields.io/badge/status-active-success?style=flat-square)
![Python Version](https://img.shields.io/badge/python-3.8%2B-blue?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

## 🌟 Key Features

* **🔐 Secure Authentication System**
    * Built-in registration and login functionality.
    * User credentials are securely managed in a local JSON database, ensuring data privacy and persistence across sessions.

* **🧠 Advanced Sentiment Analysis**
    * Analyze the emotional tone of any text input instantly.
    * Returns precise confidence scores (e.g., Positive: 98%), allowing for nuanced understanding of user feedback or social media posts.

* **🔍 Custom Named Entity Recognition (NER)**
    * Go beyond simple keyword search. Extract specific information—such as programming languages, locations, or dates—based on context.
    * **Dynamic Targeting:** Users can specify the *type* of entity they are looking for (e.g., searching specifically for "programming languages" in a tech review).

* **🎨 Modern Dark-Mode GUI**
    * A fully custom interface built with `Tkinter`.
    * Features a professional color palette (Dark Slate/Teal), intuitive navigation, and responsive layouts.

## 🛠️ Technology Stack

* **Frontend:** Python Tkinter (Custom styled widgets)
* **Backend Logic:** Python 3.x
* **AI Engine:** [NLP Cloud Client](https://pypi.org/project/nlpcloud/) (connects to models like `distilbert`, `gpt-j`, etc.)
* **Data Persistence:** JSON-based local storage (`db.json`)

## 📂 Repository Structure

```text
├── resources/
│   └── favicon.ico       # App icon assets
├── app.py                # Main entry point and GUI logic
├── myapi.py              # Wrapper class for NLP Cloud API interactions
├── mydb.py               # Database class for handling user authentication
├── db.json               # Local database file (auto-generated/updated)
└── README.md             # Project documentation