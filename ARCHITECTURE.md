# Architecture Documentation

## System Architecture Overview

This document provides an in-depth look at the sentiment-aware conversational AI system architecture, design decisions, and implementation details.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface Layer                     │
│                    (Console I/O / CLI)                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
┌─────────────────────────────────────────────────────────────┐
│                  Emotion Analysis Module                     │
│                                                              │
│  ┌──────────────┐         ┌─────────────────┐              │
│  │   TextBlob   │────────→│   Polarity      │              │
│  │   Analyzer   │         │   Calculation   │              │
│  └──────────────┘         └─────────────────┘              │
│                                   │                          │
│                                   ↓                          │
│                         ┌──────────────────┐                │
│                         │  5-Level         │                │
│                         │  Classification  │                │
│                         └──────────────────┘                │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
┌─────────────────────────────────────────────────────────────┐
│              Conversation Management Layer                   │
│                                                              │
│  ┌──────────────────────────────────────────────────┐      │
│  │          Conversation History Buffer             │      │
│  │  (Maintains context across multiple turns)       │      │
│  └──────────────────────────────────────────────────┘      │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
┌─────────────────────────────────────────────────────────────┐
│                Response Generation Layer                     │
│                                                              │
│  ┌───────────────┐        ┌──────────────────┐             │
│  │  Tokenizer    │───────→│  DialoGPT Model  │             │
│  │  (GPT-2 BPE)  │        │   (345M params)  │             │
│  └───────────────┘        └──────────────────┘             │
│                                   │                          │
│                                   ↓                          │
│                         ┌──────────────────┐                │
│                         │ Hybrid Sampling  │                │
│                         │ (Top-k + Top-p)  │                │
│                         └──────────────────┘                │
│                                   │                          │
│                                   ↓                          │
│                         ┌──────────────────┐                │
│                         │    Decoding      │                │
│                         └──────────────────┘                │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
                  AI Response
```

## Core Components

### 1. Emotion Detection Engine

**Technology**: TextBlob NLP Library

**Purpose**: Quantify the emotional content of user messages using a 5-level classification system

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

**Emotion Classification System**:

| Emotion Level | Polarity Range | Description | Examples |
|--------------|----------------|-------------|----------|
| Very Happy 🌟 | > 0.4 | Highly positive, enthusiastic | "I'm so excited!", "This is amazing!" |
| Happy 🙂 | 0.1 to 0.4 | Moderately positive | "That's nice", "I feel good" |
| Neutral 😐 | -0.1 to 0.1 | Balanced, factual | "The meeting is at 3pm", "It's raining" |
| Sad 😟 | -0.4 to -0.1 | Moderately negative | "I'm disappointed", "That's unfortunate" |
| Angry/Upset 😡 | < -0.4 | Highly negative, frustrated | "I hate this!", "This is terrible!" |

**Why 5 Levels Instead of 3?**

- Provides more nuanced emotional understanding
- Distinguishes between moderate and extreme emotions
- Enables more contextually appropriate responses
- Better reflects the spectrum of human emotions

**Polarity Calculation**: TextBlob uses a pre-trained sentiment analyzer that assigns scores based on:
- Adjective sentiment (e.g., "great" = positive, "terrible" = negative)
- Intensifiers (e.g., "very", "extremely" amplify sentiment)
- Negation handling (e.g., "not good" reverses sentiment)

---

### 2. Language Model Core (DialoGPT)

**Model**: Microsoft DialoGPT-medium

**Specifications**:
- **Parameters**: 345 million
- **Architecture**: 24-layer Transformer decoder
- **Training Data**: 147M conversation exchanges from Reddit
- **Vocabulary Size**: 50,257 tokens (GPT-2 BPE encoding)
- **Context Window**: 1024 tokens (~750-800 words)

**Why DialoGPT?**

1. **Conversational Training**: Unlike GPT-2 (trained on articles/books), DialoGPT is specifically trained on dialogue
2. **Multi-turn Capability**: Designed to handle context across conversation turns
3. **Proven Performance**: Achieves near-human evaluation scores on dialogue tasks
4. **Efficiency**: Medium variant balances quality with computational requirements

**Model Loading**:
```python
print("System: Initializing Neural Network (Downloading files if first run)...")
model_name = "microsoft/DialoGPT-medium"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
```

**First-Time Setup**:
- Downloads ~1.5GB of model weights
- Cached locally in `~/.cache/huggingface/`
- Subsequent runs load from cache instantly

---

### 3. Conversation Memory System

**Purpose**: Enable coherent multi-turn dialogues by maintaining context

**Implementation**: Token ID accumulation strategy

```python
# Initialize empty memory
chat_history_ids = None

# Each conversation turn:
new_user_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, 
                                      return_tensors='pt')

# Concatenate with history
bot_input_ids = torch.cat([chat_history_ids, new_user_input_ids], dim=-1) \
                if chat_history_ids is not None else new_user_input_ids

# Generate and update history
chat_history_ids = model.generate(bot_input_ids, ...)
```

**Memory Management**:
- Conversation history grows with each exchange
- Automatically truncated if exceeding 1024 token limit
- Recent context prioritized over distant history

**Context Window Strategy**:
```
Turn 1: [User1] → [Bot1]
Turn 2: [User1][Bot1][User2] → [Bot2]
Turn 3: [User1][Bot1][User2][Bot2][User3] → [Bot3]
```

This enables the bot to:
- Remember previous topics
- Understand pronouns and references
- Maintain conversational continuity

---

### 4. Response Generation Pipeline

**Technique**: Hybrid Sampling (Top-k + Nucleus)

**Parameters**:
```python
chat_history_ids = model.generate(
    bot_input_ids,
    max_length=1000,           # Maximum total tokens
    pad_token_id=tokenizer.eos_token_id,
    no_repeat_ngram_size=3,    # Prevent 3-word phrase repetition
    do_sample=True,            # Enable stochastic sampling
    top_k=50,                  # Consider top 50 likely words
    top_p=0.9,                 # Nucleus sampling threshold
    temperature=0.75           # Sampling temperature
)
```

**Generation Strategy Explained**:

1. **Top-k Sampling (top_k=50)**:
   - Filters to the 50 most probable next words
   - Prevents selection of extremely unlikely words
   - First layer of quality control

2. **Nucleus Sampling (top_p=0.9)**:
   - From the top-k words, selects from top 90% cumulative probability
   - Dynamic vocabulary size based on probability distribution
   - Second layer ensuring natural flow

3. **Why Both?**:
   ```
   All possible words (50,257)
        ↓
   Top-k filters to 50 words
        ↓
   Top-p selects from ~10-30 words (depending on distribution)
        ↓
   Sample one word probabilistically
   ```
   
   This double filtering ensures responses are:
   - Creative (not always the most likely word)
   - Coherent (not choosing random unlikely words)
   - Natural (vocabulary size adapts to context)

4. **Temperature (0.75)**:
   - Scales probability distribution
   - Lower (0.5) → More conservative, predictable
   - Higher (1.0) → More creative, diverse
   - 0.75 optimized for engaging, natural conversation

5. **No-Repeat-Ngram (size=3)**:
   - Prevents repeating the same 3-word sequence
   - Avoids patterns like "I think I think I think"
   - Ensures varied, non-robotic responses

**Decoding Process**:
```python
# Extract only new tokens (the response)
bot_response_ids = chat_history_ids[:, bot_input_ids.shape[-1]:]
bot_response_text = tokenizer.decode(bot_response_ids[0], skip_special_tokens=True)
```

---

## Data Flow Example

Let's trace a complete conversation turn:

**User Input**: "I'm so excited about my new job!"

### Step 1: Emotion Analysis
```
TextBlob Analysis:
├── Input: "I'm so excited about my new job!"
├── Polarity: 0.65 (positive)
├── Subjectivity: 0.9 (highly subjective)
└── Classification: Very Happy 🌟 (0.65 > 0.4)
```

### Step 2: Tokenization
```
Input: "I'm so excited about my new job!"
Tokens: [40, 1101, 523, 6568, 546, 616, 649, 1693, 0]
         I   'm   so  excited about my  new job   !
+ EOS Token: [50256]
```

### Step 3: Context Encoding
```
Previous History: [tokens from earlier conversation...]
New Input: [40, 1101, 523, 6568, 546, 616, 649, 1693, 0, 50256]
Combined: [History_tokens... + New_tokens]
```

### Step 4: Neural Generation
```
Model Forward Pass:
├── Input: Combined context tokens
├── Processing: 24 transformer layers
├── Output: Probability distribution over 50,257 tokens
├── Top-k: Filter to top 50 tokens
├── Top-p: Sample from top 90% of those 50
├── Temperature: Apply 0.75 scaling
└── Selected token: Most probable from filtered set
```

### Step 5: Iterative Generation
```
Repeat Step 4 until:
- EOS token is generated, OR
- Maximum length (1000) is reached
```

### Step 6: Decoding
```
Generated Token IDs: [2504, 338, 7932, 0, 1867, 481, 345, 307, 1804, 30]
Decoded Text: "That's wonderful! What will you be doing?"
```

### Step 7: Display
```
[Emotion Analysis: Very Happy 🌟]
AI: That's wonderful! What will you be doing?
------------------------------
```

---

## Performance Considerations

### Computational Requirements

**CPU Mode** (default):
- Response generation: 2-5 seconds
- RAM usage: ~2-3 GB
- Suitable for: Development, testing, demos

**GPU Mode** (if available):
- Response generation: 0.3-0.8 seconds
- VRAM usage: ~2 GB
- Suitable for: Production, real-time applications

**Enabling GPU** (optional):
```python
import torch

# Check GPU availability
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

# Move model to GPU
model = model.to(device)

# Move inputs to GPU during generation
new_user_input_ids = new_user_input_ids.to(device)
```

### Memory Optimization

**Conversation Length Management**:
```python
# Current implementation automatically handles this via max_length
# History is implicitly truncated when combined context exceeds 1000 tokens

# For manual control:
MAX_HISTORY_TOKENS = 800
if chat_history_ids.shape[-1] > MAX_HISTORY_TOKENS:
    chat_history_ids = chat_history_ids[:, -MAX_HISTORY_TOKENS:]
```

---

## Design Decisions & Rationale

### Why TextBlob over VADER or Transformer-based sentiment?

**Chosen**: TextBlob

**Alternatives Considered**:
- VADER (Valence Aware Dictionary and sEntiment Reasoner)
- DistilBERT Sentiment Model

**Reasoning**:
1. **Simplicity**: Single-line API, no training required
2. **Speed**: Rule-based, instant analysis (<1ms)
3. **Transparency**: Easy to understand and debug
4. **Sufficient Accuracy**: ~70-80% for general sentiment
5. **Educational Value**: Clear demonstration of NLP concepts

**Trade-offs**:
- ❌ Less accurate than transformer-based models
- ❌ Struggles with sarcasm and complex emotions
- ✅ Fast, lightweight, explainable
- ✅ No GPU required for sentiment analysis

### Why DialoGPT-medium over small/large?

**Chosen**: Medium (345M parameters)

**Alternatives**:
- Small (117M parameters)
- Large (762M parameters)

**Trade-off Matrix**:

| Model | Quality | Speed (CPU) | Memory | Download Size |
|-------|---------|-------------|--------|---------------|
| Small | ⭐⭐ | ⭐⭐⭐ | 500MB | 500MB |
| **Medium** | **⭐⭐⭐** | **⭐⭐** | **1.5GB** | **1.5GB** |
| Large | ⭐⭐⭐⭐ | ⭐ | 3GB | 3GB |

**Medium is optimal for**:
- Educational/college projects
- Personal computers without dedicated GPUs
- Balance between quality and accessibility

### Why Hybrid Sampling (Top-k + Top-p)?

**Chosen**: top_k=50 + top_p=0.9

**Alternatives**:
- Greedy decoding (always pick most likely)
- Pure top-k sampling
- Pure nucleus (top-p) sampling
- Beam search

**Reasoning**:
1. **Quality**: Better than greedy, more coherent than pure random
2. **Diversity**: Avoids repetitive outputs
3. **Control**: Two parameters for fine-tuning
4. **Proven**: Used in production chatbots (ChatGPT, Claude, etc.)

**Comparison**:

| Method | Creativity | Coherence | Speed | Best For |
|--------|-----------|-----------|-------|----------|
| Greedy | ⭐ | ⭐⭐⭐ | ⭐⭐⭐ | Translation |
| Top-k only | ⭐⭐ | ⭐⭐ | ⭐⭐⭐ | Simple chatbots |
| **Top-k + Top-p** | **⭐⭐⭐** | **⭐⭐⭐** | **⭐⭐** | **Conversation** |
| Beam search | ⭐ | ⭐⭐⭐⭐ | ⭐ | Summarization |

### Why Temperature = 0.75?

**Chosen**: 0.75

**Range**: 0.0 (deterministic) to 2.0 (very random)

**Sweet Spots**:
- 0.5-0.6: Formal, consistent, safe
- **0.7-0.8: Conversational, engaging** ← Our choice
- 0.9-1.0: Creative, unpredictable
- 1.1+: Increasingly incoherent

**Why 0.75 specifically?**
- Tested empirically for best conversation quality
- Balances creativity with reliability
- Produces engaging responses without nonsense
- Falls within the "conversational" range

---

## Extensibility & Future Enhancements

### Potential Improvements

1. **Fine-tuning on Custom Data**:
   ```python
   from transformers import Trainer, TrainingArguments
   
   # Fine-tune on domain-specific conversations
   trainer = Trainer(
       model=model,
       args=training_args,
       train_dataset=custom_dataset
   )
   trainer.train()
   ```

2. **Emotion-Conditioned Generation**:
   ```python
   # Adjust temperature based on detected emotion
   if emotion == "Angry/Upset 😡":
       temperature = 0.6  # More careful, empathetic
   elif emotion == "Very Happy 🌟":
       temperature = 0.85  # More enthusiastic
   ```

3. **Multi-modal Support**:
   - Add image understanding with CLIP
   - Voice input/output with Whisper + TTS
   - Emoji/GIF suggestions based on emotion

4. **Conversation Persistence**:
   ```python
   import json
   
   def save_conversation(history, filename):
       with open(filename, 'w') as f:
           json.dump(history, f)
   
   def load_conversation(filename):
       with open(filename, 'r') as f:
           return json.load(f)
   ```

5. **Response Ranking**:
   ```python
   # Generate multiple candidates, select best
   candidates = model.generate(..., num_return_sequences=5)
   best_response = rank_by_coherence_and_sentiment(candidates)
   ```

---

## Security & Safety Considerations

### Input Validation
```python
def validate_input(user_input):
    # Limit length to prevent memory issues
    if len(user_input) > 500:
        return user_input[:500]
    
    # Remove potentially harmful characters
    return user_input.strip()
```

### Output Filtering
```python
# Monitor for inappropriate content
UNSAFE_PATTERNS = ["harmful_word1", "harmful_word2"]

def is_safe_response(response):
    return not any(pattern in response.lower() 
                   for pattern in UNSAFE_PATTERNS)
```

### Rate Limiting
```python
import time

last_request_time = 0
MIN_REQUEST_INTERVAL = 1  # seconds

def rate_limit():
    global last_request_time
    current_time = time.time()
    if current_time - last_request_time < MIN_REQUEST_INTERVAL:
        time.sleep(MIN_REQUEST_INTERVAL)
    last_request_time = current_time
```

---

## Testing Strategy

### Unit Tests
```python
def test_emotion_detection():
    assert detect_emotion("I love this!") == "Very Happy 🌟"
    assert detect_emotion("This is terrible!") == "Angry/Upset 😡"
    assert detect_emotion("The meeting is at 3pm") == "Neutral 😐"
```

### Integration Tests
```python
def test_full_conversation():
    # Simulate a conversation
    responses = []
    history = None
    
    for user_msg in ["Hello", "I'm happy", "Tell me more"]:
        response, history = generate_response(user_msg, history)
        responses.append(response)
    
    assert len(responses) == 3
    assert all(len(r) > 0 for r in responses)
```

---

## Conclusion

This architecture demonstrates a practical, educational implementation of sentiment-aware conversational AI. The design prioritizes:

✅ **Clarity**: Easy to understand and modify
✅ **Performance**: Balanced speed and quality
✅ **Extensibility**: Clear paths for enhancement
✅ **Accessibility**: Runs on consumer hardware

The 5-level emotion classification, hybrid sampling strategy, and memory management work together to create engaging, contextually-aware conversations.

For usage examples, see [docs/usage.md](docs/usage.md).  
For API documentation, see [docs/api.md](docs/api.md).
