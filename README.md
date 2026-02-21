# Sentiment-Aware Conversational AI 🤖💬

An intelligent conversational agent that doesn't just respond to words—it understands emotions. This project implements sentiment-aware response generation using advanced NLP and transformer-based neural networks to create genuinely human-like dialogue.

## 🎯 Overview

Traditional chatbots respond mechanically to text inputs. This project goes beyond that by:
- **Analyzing emotional context** using Natural Language Processing
- **Generating contextually appropriate responses** based on detected sentiment
- **Maintaining conversational memory** for coherent multi-turn dialogues
- **Producing diverse, non-repetitive outputs** using advanced sampling techniques

## ✨ Key Features

### 🎭 Emotion-Injected Dialogue
The system calculates the user's emotional state across 5 levels (Very Happy 🌟, Happy 🙂, Neutral 😐, Sad 😟, Angry/Upset 😡) using sentiment analysis and displays it in real-time. This emotional awareness enables the AI to respond with appropriate tone and empathy.

### 🧠 Recursive Memory
Unlike stateless chatbots, this agent remembers previous conversation turns. You can ask follow-up questions, refer to earlier topics, and maintain a natural conversational flow.

### 🎲 Non-Linear Generation
Implements Nucleus Sampling (top-p) combined with Top-k sampling to ensure varied, creative responses. The bot avoids repetitive patterns and generates fresh dialogue every time.

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.13 |
| **LLM Core** | Microsoft DialoGPT-medium |
| **NLP Engine** | TextBlob |
| **Framework** | Hugging Face Transformers + PyTorch |
| **Model Type** | Transformer-based (trained on billions of conversational exchanges) |

### Why These Technologies?

- **DialoGPT-medium**: A 345M parameter model specifically trained for multi-turn conversations, making it ideal for natural dialogue
- **TextBlob**: Provides robust sentiment analysis with polarity (-1 to +1) and subjectivity (0 to 1) metrics
- **PyTorch**: Powers the neural network computations with GPU acceleration support
- **Hugging Face**: Simplifies model loading, tokenization, and generation

## 🚀 Quick Start

### Prerequisites
- Python 3.13 or higher
- 4GB+ RAM (8GB recommended for smooth performance)
- Internet connection (for initial model download)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/sentiment-aware-chatbot.git
cd sentiment-aware-chatbot
```

2. **Create a virtual environment** (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Download TextBlob corpora**
```bash
python -m textblob.download_corpora
```

### Usage

Run the chatbot:
```bash
python chatbot.py
```

**Example Conversation:**
```
==================================================
🤖 AI CHATBOT ONLINE (Neural Network Mode)
Type 'quit' to exit.
==================================================

You: I'm feeling really happy today!
[Emotion Analysis: Happy 🙂]
AI: That's wonderful to hear! What's making your day so great?

You: I just got accepted into my dream university!
[Emotion Analysis: Very Happy 🌟]
AI: Congratulations! That's such an amazing achievement. You must have worked really hard for this!
```

Type `quit`, `exit`, or `bye` to end the conversation.

## 📊 How It Works

### Architecture Pipeline

```
User Input
    ↓
[TextBlob Sentiment Analysis]
    ↓
[Polarity Calculation]
    ↓
[5-Level Emotion Classification]
    ↓
[DialoGPT Tokenization]
    ↓
[Context + History Encoding]
    ↓
[Neural Network Generation (Top-k + Nucleus Sampling)]
    ↓
AI Response
```

### Emotion Detection Breakdown

The system uses a 5-level emotion classification:

- **Very Happy 🌟**: Polarity > 0.4 (Highly positive emotions)
- **Happy 🙂**: 0.1 ≤ Polarity ≤ 0.4 (Moderately positive)
- **Neutral 😐**: -0.1 < Polarity < 0.1 (Balanced/factual)
- **Sad 😟**: -0.4 ≤ Polarity ≤ -0.1 (Moderately negative)
- **Angry/Upset 😡**: Polarity < -0.4 (Highly negative emotions)

### Response Generation

The system uses a hybrid sampling approach:
- **Top-k Sampling (k=50)**: Considers only the top 50 most likely next words
- **Nucleus Sampling (top_p=0.9)**: Selects from the top 90% probability mass
- **Temperature (0.75)**: Optimized for natural, engaging conversation

This combination balances creativity with coherence, preventing both repetitive and nonsensical outputs.

## 📁 Project Structure

```
sentiment-aware-chatbot/
├── chatbot.py              # Main application file
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── ARCHITECTURE.md        # Detailed system design
├── CONTRIBUTING.md        # Contribution guidelines
├── LICENSE                # MIT License
├── .gitignore            # Git ignore rules
└── docs/                 # Additional documentation
    ├── installation.md   # Detailed setup guide
    ├── usage.md         # Advanced usage examples
    └── api.md           # Code documentation
```

## 🎓 Educational Value

This project demonstrates:
- Integration of multiple NLP techniques
- Transformer architecture implementation
- Sentiment analysis applications
- Conversational AI design patterns
- Neural text generation strategies
- Hybrid sampling techniques (Top-k + Nucleus)

Perfect for understanding how modern chatbots work beyond simple pattern matching.

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Microsoft** for the DialoGPT model
- **Hugging Face** for the Transformers library
- **TextBlob** for accessible NLP tools

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Made with ❤️ for understanding human conversation**
