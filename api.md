# API Documentation

Code-level documentation for the Sentiment-Aware Conversational AI project.

## Table of Contents

- [Module Overview](#module-overview)
- [Core Functions](#core-functions)
- [Constants](#constants)
- [Code Examples](#code-examples)
- [Testing](#testing)

## Module Overview

### chatbot.py

Main application file containing the conversational AI implementation.

**Responsibilities**:
- Emotion analysis of user input using TextBlob
- Response generation using DialoGPT
- Conversation history management
- User interface handling

**Dependencies**:
```python
import torch                          # Neural network operations
from transformers import AutoModelForCausalLM, AutoTokenizer
from textblob import TextBlob         # Sentiment analysis
```

---

## Core Functions

### `detect_emotion(text)`

Analyzes the emotional tone of input text using 5-level classification.

**Parameters**:
- `text` (str): Input text to analyze

**Returns**:
- `str`: Emotion label from:
  - "Very Happy 🌟" (polarity > 0.4)
  - "Happy 🙂" (0.1 ≤ polarity ≤ 0.4)
  - "Neutral 😐" (-0.1 < polarity < 0.1)
  - "Sad 😟" (-0.4 ≤ polarity ≤ -0.1)
  - "Angry/Upset 😡" (polarity < -0.4)

**Implementation**:
```python
def detect_emotion(text):
    """Analyzes the emotional tone of the input."""
    score = TextBlob(text).sentiment.polarity
    if score > 0.4: return "Very Happy 🌟"
    elif 0.1 <= score <= 0.4: return "Happy 🙂"
    elif -0.1 < score < 0.1: return "Neutral 😐"
    elif -0.4 <= score <= -0.1: return "Sad 😟"
    else: return "Angry/Upset 😡"
```

**Example**:
```python
emotion = detect_emotion("I love this project!")
print(emotion)  # "Very Happy 🌟"

emotion = detect_emotion("The meeting is at 3pm")
print(emotion)  # "Neutral 😐"

emotion = detect_emotion("This is terrible!")
print(emotion)  # "Angry/Upset 😡"
```

**Performance**: O(n) where n is text length, typically < 1ms

---

### `chat()`

Main conversation loop handling user interaction.

**Parameters**: None

**Returns**: None (runs until user quits)

**Behavior**:
```
1. Initialize conversation history (chat_history_ids = None)
2. Print welcome message
3. Loop:
   a. Get user input
   b. Check for exit commands ("quit", "exit", "bye")
   c. Tokenize input
   d. Analyze emotion
   e. Generate response using DialoGPT
   f. Decode and display response
4. Print goodbye message on exit
```

**Flow Diagram**:
```
Start
  ↓
Initialize (model, tokenizer, history)
  ↓
Display welcome
  ↓
[Loop]
├─ Get input
├─ Exit? → Yes → Goodbye
├─ No ↓
├─ Tokenize
├─ Detect emotion
├─ Combine with history
├─ Generate response
├─ Decode
├─ Display
└─ Back to loop
```

**Exit Commands**:
- "quit"
- "exit"
- "bye"
- Ctrl+C (KeyboardInterrupt)

---

## Constants

### Model Configuration

```python
# Model identifier
model_name = "microsoft/DialoGPT-medium"

# Generation parameters
max_length = 1000              # Maximum total tokens
no_repeat_ngram_size = 3       # Prevent 3-word phrase repetition
top_k = 50                     # Consider top 50 likely words
top_p = 0.9                    # Nucleus sampling threshold
temperature = 0.75             # Sampling temperature (0.0-2.0)
```

### Emotion Thresholds

```python
# Defined in detect_emotion() function
VERY_HAPPY_THRESHOLD = 0.4     # Polarity > 0.4
HAPPY_THRESHOLD = 0.1          # 0.1 ≤ Polarity ≤ 0.4
NEUTRAL_RANGE = 0.1            # -0.1 < Polarity < 0.1
SAD_THRESHOLD = -0.1           # -0.4 ≤ Polarity ≤ -0.1
ANGRY_THRESHOLD = -0.4         # Polarity < -0.4
```

---

## Code Examples

### Basic Usage

```python
# Run the chatbot
if __name__ == "__main__":
    chat()
```

### Standalone Emotion Detection

```python
from textblob import TextBlob

def detect_emotion(text):
    """Analyzes the emotional tone of the input."""
    score = TextBlob(text).sentiment.polarity
    if score > 0.4: return "Very Happy 🌟"
    elif 0.1 <= score <= 0.4: return "Happy 🙂"
    elif -0.1 < score < 0.1: return "Neutral 😐"
    elif -0.4 <= score <= -0.1: return "Sad 😟"
    else: return "Angry/Upset 😡"

# Test
print(detect_emotion("I'm excited!"))  # "Happy 🙂"
```

### Manual Response Generation

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Initialize
model_name = "microsoft/DialoGPT-medium"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Encode input
user_input = "Hello!"
new_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, 
                                 return_tensors='pt')

# Generate (single turn, no history)
chat_history_ids = model.generate(
    new_input_ids,
    max_length=1000,
    pad_token_id=tokenizer.eos_token_id,
    no_repeat_ngram_size=3,
    do_sample=True,
    top_k=50,
    top_p=0.9,
    temperature=0.75
)

# Decode
response_ids = chat_history_ids[:, new_input_ids.shape[-1]:]
response = tokenizer.decode(response_ids[0], skip_special_tokens=True)
print(f"AI: {response}")
```

### Multi-Turn Conversation

```python
# Initialize
history = None

# Turn 1
user_msg = "I like pizza"
new_ids = tokenizer.encode(user_msg + tokenizer.eos_token, return_tensors='pt')
bot_input = new_ids if history is None else torch.cat([history, new_ids], dim=-1)
history = model.generate(bot_input, max_length=1000, ..., top_k=50, top_p=0.9, temperature=0.75)
response = tokenizer.decode(history[:, bot_input.shape[-1]:][0], skip_special_tokens=True)
print(response)  # "That's great! What toppings do you like?"

# Turn 2
user_msg = "Pepperoni is my favorite"
new_ids = tokenizer.encode(user_msg + tokenizer.eos_token, return_tensors='pt')
bot_input = torch.cat([history, new_ids], dim=-1)
history = model.generate(bot_input, max_length=1000, ..., top_k=50, top_p=0.9, temperature=0.75)
response = tokenizer.decode(history[:, bot_input.shape[-1]:][0], skip_special_tokens=True)
print(response)  # References pizza/pepperoni from earlier
```

### Custom Generation Parameters

```python
# More creative responses
history = model.generate(
    bot_input_ids,
    max_length=1500,       # Longer responses
    top_k=100,             # More word choices
    top_p=0.95,            # Higher nucleus
    temperature=0.9,       # More creative
    no_repeat_ngram_size=2
)

# More conservative responses
history = model.generate(
    bot_input_ids,
    max_length=500,        # Shorter responses
    top_k=30,              # Fewer word choices
    top_p=0.7,             # Lower nucleus
    temperature=0.5,       # More predictable
    no_repeat_ngram_size=3
)
```

### Emotion-Based Response Adaptation

```python
def chat_with_emotion_awareness(user_input, history):
    """Generate response with emotion-aware parameter adjustment."""
    
    # Analyze emotion
    emotion = detect_emotion(user_input)
    score = TextBlob(user_input).sentiment.polarity
    
    # Adjust temperature based on emotion
    if score < -0.3:  # Very negative
        temp = 0.6  # More careful, empathetic
    elif score > 0.5:  # Very positive
        temp = 0.85  # More enthusiastic
    else:
        temp = 0.75  # Balanced
    
    # Encode input
    new_ids = tokenizer.encode(user_input + tokenizer.eos_token, 
                               return_tensors='pt')
    
    # Combine with history
    bot_input = new_ids if history is None else torch.cat([history, new_ids], dim=-1)
    
    # Generate with adjusted temperature
    history = model.generate(
        bot_input,
        max_length=1000,
        top_k=50,
        top_p=0.9,
        temperature=temp,  # Emotion-adjusted
        no_repeat_ngram_size=3,
        pad_token_id=tokenizer.eos_token_id,
        do_sample=True
    )
    
    # Decode
    response_ids = history[:, bot_input.shape[-1]:]
    response = tokenizer.decode(response_ids[0], skip_special_tokens=True)
    
    return response, emotion, history
```

### GPU Acceleration

```python
import torch

# Check GPU availability
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

# Move model to GPU
model = model.to(device)

# During generation, move inputs to GPU
new_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, 
                                 return_tensors='pt').to(device)

if chat_history_ids is not None:
    chat_history_ids = chat_history_ids.to(device)

# Generate (automatically on GPU)
chat_history_ids = model.generate(...)

# Response stays on GPU until decoded
```

### Conversation Export

```python
import json
from datetime import datetime

def export_conversation(messages, filepath):
    """
    Export conversation to JSON file.
    
    Args:
        messages: List of dicts with 'user', 'bot', 'emotion' keys
        filepath: Output file path
    """
    data = {
        'timestamp': datetime.now().isoformat(),
        'model': model_name,
        'messages': messages
    }
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)

# Usage
conversation = []

user_msg = "Hello!"
response, history = generate_response(user_msg, None)
emotion = detect_emotion(user_msg)

conversation.append({
    'user': user_msg,
    'bot': response,
    'emotion': emotion
})

export_conversation(conversation, 'chat_log.json')
```

---

## Testing

### Unit Tests

```python
import unittest
from chatbot import detect_emotion

class TestEmotionDetection(unittest.TestCase):
    
    def test_very_happy(self):
        emotion = detect_emotion("I'm so excited about this!")
        self.assertEqual(emotion, "Very Happy 🌟")
    
    def test_happy(self):
        emotion = detect_emotion("That's nice")
        self.assertEqual(emotion, "Happy 🙂")
    
    def test_neutral(self):
        emotion = detect_emotion("The meeting is at 3pm")
        self.assertEqual(emotion, "Neutral 😐")
    
    def test_sad(self):
        emotion = detect_emotion("I'm disappointed")
        self.assertEqual(emotion, "Sad 😟")
    
    def test_angry(self):
        emotion = detect_emotion("This is terrible!")
        self.assertEqual(emotion, "Angry/Upset 😡")

if __name__ == '__main__':
    unittest.main()
```

### Integration Test

```python
def test_full_conversation():
    """Test complete conversation flow."""
    
    # Simulate conversation
    history = None
    test_inputs = [
        "Hello",
        "I'm feeling happy today",
        "What should I do?"
    ]
    
    responses = []
    for user_input in test_inputs:
        # Encode
        new_ids = tokenizer.encode(user_input + tokenizer.eos_token, 
                                   return_tensors='pt')
        
        # Combine with history
        bot_input = new_ids if history is None else torch.cat([history, new_ids], dim=-1)
        
        # Generate
        history = model.generate(bot_input, max_length=1000, top_k=50, 
                                top_p=0.9, temperature=0.75, 
                                no_repeat_ngram_size=3,
                                pad_token_id=tokenizer.eos_token_id,
                                do_sample=True)
        
        # Decode
        response_ids = history[:, bot_input.shape[-1]:]
        response = tokenizer.decode(response_ids[0], skip_special_tokens=True)
        responses.append(response)
    
    # Verify
    assert len(responses) == 3
    assert all(len(r) > 0 for r in responses)
    print("✓ Conversation test passed")
```

---

## Error Handling

### Input Validation

```python
def validate_input(user_input):
    """
    Validate user input before processing.
    
    Args:
        user_input: User's message
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not user_input or user_input.isspace():
        return False
    
    if len(user_input) > 1000:  # Prevent extremely long inputs
        return False
    
    return True

# Usage
user_input = input("You: ")
if not validate_input(user_input):
    print("Invalid input. Please try again.")
else:
    # Process normally
    pass
```

### Exception Handling

```python
try:
    # Generate response
    chat_history_ids = model.generate(...)
except torch.cuda.OutOfMemoryError:
    print("GPU out of memory. Switching to CPU...")
    model = model.to('cpu')
    chat_history_ids = chat_history_ids.to('cpu')
except Exception as e:
    print(f"Error generating response: {e}")
    response = "Sorry, I encountered an error. Please try again."
```

---

## Performance Optimization

### Memory Management

```python
def truncate_history(chat_history_ids, max_tokens=800):
    """
    Truncate conversation history to prevent memory issues.
    
    Args:
        chat_history_ids: Current conversation context
        max_tokens: Maximum tokens to keep
        
    Returns:
        Truncated history tensor
    """
    if chat_history_ids.shape[-1] > max_tokens:
        return chat_history_ids[:, -max_tokens:]
    return chat_history_ids
```

### Response Caching (for repeated inputs)

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def cached_emotion_detection(text):
    """Cache emotion analysis for repeated inputs."""
    return detect_emotion(text)
```

---

## Complete Working Example

Here's a minimal working example combining all components:

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from textblob import TextBlob

# Initialize
print("Loading model...")
model_name = "microsoft/DialoGPT-medium"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

def detect_emotion(text):
    score = TextBlob(text).sentiment.polarity
    if score > 0.4: return "Very Happy 🌟"
    elif 0.1 <= score <= 0.4: return "Happy 🙂"
    elif -0.1 < score < 0.1: return "Neutral 😐"
    elif -0.4 <= score <= -0.1: return "Sad 😟"
    else: return "Angry/Upset 😡"

# Chat
history = None
print("Chatbot ready! (Type 'quit' to exit)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit", "bye"]:
        print("Goodbye!")
        break
    
    # Emotion
    emotion = detect_emotion(user_input)
    
    # Generate
    new_ids = tokenizer.encode(user_input + tokenizer.eos_token, 
                               return_tensors='pt')
    bot_input = new_ids if history is None else torch.cat([history, new_ids], dim=-1)
    history = model.generate(bot_input, max_length=1000, top_k=50, 
                            top_p=0.9, temperature=0.75, 
                            no_repeat_ngram_size=3,
                            pad_token_id=tokenizer.eos_token_id,
                            do_sample=True)
    
    # Decode
    response = tokenizer.decode(history[:, bot_input.shape[-1]:][0], 
                               skip_special_tokens=True)
    
    print(f"\n[Emotion: {emotion}]")
    print(f"AI: {response}\n")
```

---

For architectural details, see [ARCHITECTURE.md](../ARCHITECTURE.md).  
For usage examples, see [usage.md](usage.md).
