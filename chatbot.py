import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from textblob import TextBlob

# --- 1. INITIALIZE THE BRAIN (DialoGPT) ---
print("System: Initializing Neural Network (Downloading files if first run)...")
model_name = "microsoft/DialoGPT-medium"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

def detect_emotion(text):
    """Analyzes the emotional tone of the input."""
    score = TextBlob(text).sentiment.polarity
    if score > 0.4: return "Very Happy 🌟"
    elif 0.1 <= score <= 0.4: return "Happy 🙂"
    elif -0.1 < score < 0.1: return "Neutral 😐"
    elif -0.4 <= score <= -0.1: return "Sad 😟"
    else: return "Angry/Upset 😡"

def chat():
    chat_history_ids = None # This stores the 'memory' of the chat
    print("\n" + "="*50)
    print("🤖 AI CHATBOT ONLINE (Neural Network Mode)")
    print("Type 'quit' to exit.")
    print("="*50)
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("AI: Shutting down. See you later!")
            break
        
        # --- STEP 2: PREPROCESSING ---
        # We turn your text into 'Tensors' (math) that the AI understands
        new_user_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, return_tensors='pt')
        
        # --- STEP 3: ANALYZE EMOTION ---
        emotion = detect_emotion(user_input)
        
        # --- STEP 4: GENERATE RESPONSE (The 'Brain' part) ---
        # We combine the current input with the chat history
        bot_input_ids = torch.cat([chat_history_ids, new_user_input_ids], dim=-1) if chat_history_ids is not None else new_user_input_ids
        
        # Generate the response using 'Sampling' for creativity
        chat_history_ids = model.generate(
            bot_input_ids, 
            max_length=1000, 
            pad_token_id=tokenizer.eos_token_id,
            no_repeat_ngram_size=3,
            do_sample=True,     # Makes the bot creative
            top_k=50,           # Considers top 50 likely words
            top_p=0.9,          # Nucleus sampling for natural flow
            temperature=0.75    # Controls 'randomness' (0.7-0.8 is sweet spot)
        )
        
        # --- STEP 5: DECODE AND RESPOND ---
        # We turn the math back into English words
        bot_response_ids = chat_history_ids[:, bot_input_ids.shape[-1]:]
        bot_response_text = tokenizer.decode(bot_response_ids[0], skip_special_tokens=True)
        
        print(f"\n[Emotion Analysis: {emotion}]")
        print(f"AI: {bot_response_text}")
        print("-" * 30)

if __name__ == "__main__":
    chat()
