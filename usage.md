# Usage Guide

Advanced usage examples and best practices for the Sentiment-Aware Conversational AI.

## Table of Contents

- [Basic Usage](#basic-usage)
- [Advanced Features](#advanced-features)
- [Customization](#customization)
- [Example Conversations](#example-conversations)
- [Tips & Best Practices](#tips--best-practices)
- [Integration Examples](#integration-examples)

## Basic Usage

### Starting the Chatbot

```bash
# Activate virtual environment (if not already active)
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Run the chatbot
python chatbot.py
```

### Basic Conversation

```
==================================================
🤖 AI CHATBOT ONLINE (Neural Network Mode)
Type 'quit' to exit.
==================================================

You: Hello!
[Emotion Analysis: Neutral 😐]
AI: Hi there! How can I help you today?
------------------------------

You: I'm feeling great!
[Emotion Analysis: Happy 🙂]
AI: That's wonderful to hear! What's making you feel so good?
------------------------------

You: quit
AI: Shutting down. See you later!
```

### Understanding Emotion Output

The chatbot displays emotion analysis for each message:

```
[Emotion Analysis: Happy 🙂]
```

**Emotion Levels** (5 levels based on polarity score):
- **Very Happy 🌟**: Polarity > 0.4 (Highly positive emotions)
- **Happy 🙂**: 0.1 ≤ Polarity ≤ 0.4 (Moderately positive)
- **Neutral 😐**: -0.1 < Polarity < 0.1 (Balanced/factual)
- **Sad 😟**: -0.4 ≤ Polarity ≤ -0.1 (Moderately negative)
- **Angry/Upset 😡**: Polarity < -0.4 (Highly negative emotions)

---

## Advanced Features

### 1. Context-Aware Follow-ups

The chatbot maintains conversation history for natural follow-up questions:

```
You: I went to Paris last summer.
[Emotion Analysis: Neutral 😐]
AI: Oh, how was your trip to Paris?
------------------------------

You: It was amazing! The Eiffel Tower was breathtaking.
[Emotion Analysis: Very Happy 🌟]
AI: That sounds incredible! Did you visit any museums while you were there?
------------------------------

You: Yes, the Louvre was my favorite.
[Emotion Analysis: Happy 🙂]
AI: The Louvre is fantastic! What artwork impressed you the most?
```

**Notice**: The bot remembers "Paris" and "museums" from earlier in the conversation.

### 2. Emotional Continuity

The chatbot adapts its tone based on detected sentiment:

**Very Positive Emotion**:
```
You: I just got accepted to my dream university!
[Emotion Analysis: Very Happy 🌟]
AI: That's absolutely fantastic! Congratulations on this amazing achievement!
```

**Moderately Positive**:
```
You: I had a nice day at the park.
[Emotion Analysis: Happy 🙂]
AI: That sounds pleasant! What did you do there?
```

**Moderately Negative**:
```
You: I'm really stressed about my exams.
[Emotion Analysis: Sad 😟]
AI: I understand exams can be really tough. Is there a particular subject worrying you?
```

**Very Negative**:
```
You: I'm so angry about what happened today!
[Emotion Analysis: Angry/Upset 😡]
AI: I can sense you're really upset. Do you want to talk about what happened?
```

**Neutral Information**:
```
You: The meeting is scheduled for 3 PM tomorrow.
[Emotion Analysis: Neutral 😐]
AI: Got it. Do you need any preparation help for the meeting?
```

### 3. Multi-Turn Reasoning

Complex conversations with multiple exchanges:

```
You: I want to learn a new programming language.
[Emotion Analysis: Neutral 😐]
AI: That's great! What kind of projects are you interested in building?

You: I'm thinking about web development.
[Emotion Analysis: Neutral 😐]
AI: For web development, JavaScript is very popular. Have you worked with any languages before?

You: Yes, I know Python.
[Emotion Analysis: Neutral 😐]
AI: Perfect! Since you know Python, you might find JavaScript's syntax familiar. Would you like to start with frontend or backend?

You: Frontend sounds interesting.
[Emotion Analysis: Happy 🙂]
AI: Great choice! I'd recommend starting with HTML, CSS, and then JavaScript. React is also very popular for frontend work.
```

---

## Customization

### Modifying Emotion Detection Thresholds

Edit the `detect_emotion` function in `chatbot.py`:

```python
def detect_emotion(text):
    """Analyzes the emotional tone of the input."""
    score = TextBlob(text).sentiment.polarity
    
    # Default thresholds (current)
    if score > 0.4: return "Very Happy 🌟"
    elif 0.1 <= score <= 0.4: return "Happy 🙂"
    elif -0.1 < score < 0.1: return "Neutral 😐"
    elif -0.4 <= score <= -0.1: return "Sad 😟"
    else: return "Angry/Upset 😡"
    
    # More sensitive (detects subtle emotions)
    # if score > 0.3: return "Very Happy 🌟"
    # elif 0.05 <= score <= 0.3: return "Happy 🙂"
    # elif -0.05 < score < 0.05: return "Neutral 😐"
    # elif -0.3 <= score <= -0.05: return "Sad 😟"
    # else: return "Angry/Upset 😡"
    
    # Less sensitive (only strong emotions)
    # if score > 0.6: return "Very Happy 🌟"
    # elif 0.2 <= score <= 0.6: return "Happy 🙂"
    # elif -0.2 < score < 0.2: return "Neutral 😐"
    # elif -0.6 <= score <= -0.2: return "Sad 😟"
    # else: return "Angry/Upset 😡"
```

### Adjusting Response Creativity

Modify generation parameters in the `model.generate()` call:

```python
# Original settings (balanced)
chat_history_ids = model.generate(
    bot_input_ids,
    max_length=1000,
    pad_token_id=tokenizer.eos_token_id,
    no_repeat_ngram_size=3,
    do_sample=True,
    top_k=50,
    top_p=0.9,
    temperature=0.75
)

# Conservative (more predictable, formal)
chat_history_ids = model.generate(
    bot_input_ids,
    max_length=1000,
    pad_token_id=tokenizer.eos_token_id,
    no_repeat_ngram_size=3,
    do_sample=True,
    top_k=30,          # Fewer word choices
    top_p=0.7,         # Lower nucleus
    temperature=0.5    # Lower temperature
)

# Creative (more varied, casual)
chat_history_ids = model.generate(
    bot_input_ids,
    max_length=1000,
    pad_token_id=tokenizer.eos_token_id,
    no_repeat_ngram_size=2,  # Allow more repetition
    do_sample=True,
    top_k=100,         # More word choices
    top_p=0.95,        # Higher nucleus
    temperature=0.9    # Higher temperature
)
```

### Changing Response Length

```python
# Shorter responses
max_length=500  # ~100-200 words

# Longer, detailed responses
max_length=1500  # ~300-500 words
```

### Using Different Models

```python
# Smaller, faster model (good for low-resource systems)
model_name = "microsoft/DialoGPT-small"

# Current default (balanced)
model_name = "microsoft/DialoGPT-medium"

# Larger, higher quality (requires more RAM/VRAM)
model_name = "microsoft/DialoGPT-large"
```

---

## Example Conversations

### Example 1: Emotional Support

```
You: I had a terrible day at work today.
[Emotion Analysis: Sad 😟]
AI: I'm sorry to hear that. What happened?
------------------------------

You: My project proposal got rejected.
[Emotion Analysis: Sad 😟]
AI: That must be really disappointing, especially if you put a lot of work into it. Did they give you any feedback?
------------------------------

You: They said it needs more research.
[Emotion Analysis: Neutral 😐]
AI: At least they gave you constructive feedback. That means you can improve it and resubmit, right?
------------------------------

You: I guess you're right. I'll work on it this weekend.
[Emotion Analysis: Neutral 😐]
AI: That's the spirit! Taking action is the best way forward. Do you need help planning your research?
```

### Example 2: Technical Discussion

```
You: Can you explain neural networks?
[Emotion Analysis: Neutral 😐]
AI: Sure! Neural networks are computing systems inspired by biological brains. They consist of layers of interconnected nodes that process information. What aspect would you like to know more about?
------------------------------

You: How do they learn?
[Emotion Analysis: Neutral 😐]
AI: They learn through a process called backpropagation. The network makes predictions, compares them to the correct answers, and adjusts its weights to reduce errors. This happens thousands of times during training.
------------------------------

You: That's fascinating!
[Emotion Analysis: Very Happy 🌟]
AI: I'm glad you find it interesting! Are you thinking of working with neural networks yourself?
```

### Example 3: Creative Brainstorming

```
You: I need ideas for a birthday party theme.
[Emotion Analysis: Neutral 😐]
AI: I'd love to help! How old is the birthday person and what are their interests?
------------------------------

You: She's turning 25 and loves travel and adventure.
[Emotion Analysis: Happy 🙂]
AI: Perfect! How about an "Around the World" theme? You could set up different stations representing countries she's visited or wants to visit, with food and decorations from each place.
------------------------------

You: That sounds amazing! Any other ideas?
[Emotion Analysis: Very Happy 🌟]
AI: You could also do a "Vintage Travel" theme with old maps, suitcases, and postcards as decorations. Or maybe a "Safari Adventure" with tropical elements?
```

---

## Tips & Best Practices

### Getting the Best Responses

1. **Be Specific**: 
   - ❌ "Tell me about AI"
   - ✅ "What's the difference between machine learning and deep learning?"

2. **Ask Follow-up Questions**:
   - The bot's memory improves conversation quality
   - Reference earlier parts of the conversation

3. **Express Emotions Naturally**:
   - The sentiment analysis works best with genuine emotional language
   - Don't artificially force emotional words

4. **Use Proper Punctuation**:
   - Helps the model understand sentence boundaries
   - Improves response coherence

### Conversation Length

- **Short conversations** (1-5 turns): Quick questions and answers
- **Medium conversations** (6-15 turns): In-depth discussions
- **Long conversations** (16+ turns): May experience degraded quality as context grows

**Tip**: For very long sessions, consider restarting the bot periodically to reset context.

### Handling Repetitive Responses

If the bot starts repeating itself:

1. **Rephrase your question** differently
2. **Introduce new information** to shift the topic
3. **Restart the conversation** if necessary

### Optimizing Performance

**For faster responses**:
- Use DialoGPT-small instead of medium
- Lower `max_length` parameter
- Enable GPU acceleration (if available)

**For better quality**:
- Use DialoGPT-medium or large
- Increase `max_length`
- Adjust `temperature` to 0.7-0.9 for creativity

---

## Integration Examples

### Using as a Python Module

Create a wrapper class for programmatic use:

```python
# chatbot_module.py
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from textblob import TextBlob

class SentimentChatbot:
    def __init__(self, model_name="microsoft/DialoGPT-medium"):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        self.chat_history_ids = None
        
    def detect_emotion(self, text):
        score = TextBlob(text).sentiment.polarity
        if score > 0.4: return "Very Happy 🌟"
        elif 0.1 <= score <= 0.4: return "Happy 🙂"
        elif -0.1 < score < 0.1: return "Neutral 😐"
        elif -0.4 <= score <= -0.1: return "Sad 😟"
        else: return "Angry/Upset 😡"
    
    def chat(self, user_input):
        # Analyze emotion
        emotion = self.detect_emotion(user_input)
        
        # Encode input
        new_input_ids = self.tokenizer.encode(
            user_input + self.tokenizer.eos_token,
            return_tensors='pt'
        )
        
        # Concatenate with history
        bot_input_ids = torch.cat([self.chat_history_ids, new_input_ids], dim=-1) \
                       if self.chat_history_ids is not None else new_input_ids
        
        # Generate response
        self.chat_history_ids = self.model.generate(
            bot_input_ids,
            max_length=1000,
            pad_token_id=self.tokenizer.eos_token_id,
            no_repeat_ngram_size=3,
            do_sample=True,
            top_k=50,
            top_p=0.9,
            temperature=0.75
        )
        
        # Decode response
        bot_response_ids = self.chat_history_ids[:, bot_input_ids.shape[-1]:]
        response = self.tokenizer.decode(bot_response_ids[0], skip_special_tokens=True)
        
        return response, emotion
    
    def reset(self):
        """Reset conversation history"""
        self.chat_history_ids = None

# Usage
bot = SentimentChatbot()
response, emotion = bot.chat("Hello!")
print(f"[{emotion}]")
print(f"AI: {response}")
```

### Flask Web API

```python
# app.py
from flask import Flask, request, jsonify
from chatbot_module import SentimentChatbot

app = Flask(__name__)
bot = SentimentChatbot()

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    response, emotion = bot.chat(user_input)
    
    return jsonify({
        'response': response,
        'emotion': emotion
    })

@app.route('/reset', methods=['POST'])
def reset():
    bot.reset()
    return jsonify({'status': 'conversation reset'})

if __name__ == '__main__':
    app.run(debug=True)
```

Test:
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, how are you?"}'
```

---

## Command Reference

### Starting the Chatbot

```bash
python chatbot.py
```

### Ending Conversation

Type any of:
- `quit`
- `exit`
- `bye`

### Keyboard Shortcuts

- **Ctrl+C**: Force quit (emergency exit)
- **Ctrl+D**: EOF signal (Unix-like systems)

---

## Troubleshooting Usage Issues

### Issue: Bot gives short, unhelpful responses

**Solution**: Provide more context in your messages
```
❌ "Tell me more"
✅ "Tell me more about the history of neural networks"
```

### Issue: Bot doesn't understand follow-up questions

**Solution**: Be more explicit
```
❌ "What about that?"
✅ "What about the Eiffel Tower you mentioned?"
```

### Issue: Emotion classification seems wrong

**Solution**: 
- TextBlob works best with clear emotional language
- Neutral statements may be misclassified if ambiguous
- Sarcasm is often not detected correctly

---

## Next Steps

- **Experiment** with different conversation styles
- **Modify** generation parameters to suit your needs
- **Integrate** the chatbot into your own projects
- **Contribute** improvements back to the project

For technical details, see [ARCHITECTURE.md](../ARCHITECTURE.md).  
For contributing, see [CONTRIBUTING.md](../CONTRIBUTING.md).

Happy chatting! 🤖💬
