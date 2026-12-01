# Python NLP Chatbot Application

A modular conversational chatbot prototype built in Python demonstrating core Natural Language Processing (NLP) text preprocessing, fuzzy intent matching, and graceful fallback handling.

## Features
- **Text Preprocessing Pipeline:** Normalizes user queries using lowercasing, regular expression punctuation stripping (`re`), and whitespace cleanup.
- **Fuzzy Intent Matching:** Implements sequence similarity matching (`difflib.get_close_matches`) with a configurable similarity threshold (`0.55`) to handle spelling variations and typos.
- **Dynamic Responses:** Supports real-time system responses (such as live time queries) alongside predefined knowledge intents.
- **Graceful Fallback Handling:** Safely handles unrecognized inputs and provides user guidance without breaking the conversational loop.

## Tech Stack
- **Language:** Python 3.12
- **Modules:** Python Standard Library (`re`, `difflib`, `datetime`) — zero external dependencies required

## Project Structure
```text
python-nlp-chatbot/
├── chatbot.py
└── README.md
```

## Setup & Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/bala-btech/python-nlp-chatbot.git](https://github.com/bala-btech/python-nlp-chatbot.git)
   cd python-nlp-chatbot
   ```
2. Run the chatbot directly (no third-party packages required):
   ```bash
   python chatbot.py
   ```

## Example Interaction
```text
You: hi
Bot: Hello! How can I assist you today?
You: wat is nlp
Bot: NLP stands for Natural Language Processing—it helps computers understand and respond to human language.
You: exit
Bot: Chat session ended. Goodbye!
```

## Author
**Balamurugan L**  
GitHub: [github.com/bala-btech](https://github.com/bala-btech) | LinkedIn: [linkedin.com/in/balamurugan-l](https://www.linkedin.com/in/balamurugan-l)