# Installation Guide

Complete installation instructions for the Sentiment-Aware Conversational AI project.

## System Requirements

### Minimum Requirements

- **Operating System**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **Python**: Version 3.8 or higher (3.13 recommended)
- **RAM**: 4 GB minimum
- **Storage**: 3 GB free space (for model downloads)
- **Internet**: Required for initial setup

### Recommended Requirements

- **RAM**: 8 GB or more
- **CPU**: Multi-core processor (4+ cores)
- **GPU**: NVIDIA GPU with CUDA support (optional, for faster inference)

## Standard Installation

### Step 1: Install Python

**Windows**:
1. Download Python 3.13 from [python.org](https://www.python.org/downloads/)
2. Run installer, **check "Add Python to PATH"**
3. Verify installation:
   ```bash
   python --version
   ```

**macOS**:
```bash
# Using Homebrew
brew install python@3.13

# Verify
python3 --version
```

**Linux (Ubuntu/Debian)**:
```bash
sudo apt update
sudo apt install python3.13 python3.13-venv python3-pip
python3.13 --version
```

### Step 2: Clone the Repository

```bash
# Clone via HTTPS
git clone https://github.com/yourusername/sentiment-aware-chatbot.git
cd sentiment-aware-chatbot

# Or download ZIP from GitHub and extract
```

If you don't have Git:
- **Windows/Mac**: Download from [git-scm.com](https://git-scm.com/)
- **Linux**: `sudo apt install git`

### Step 3: Create Virtual Environment

**Why use a virtual environment?**
- Isolates project dependencies
- Prevents conflicts with other Python projects
- Makes the project portable

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `transformers` - Hugging Face library for DialoGPT
- `torch` - PyTorch for neural network operations
- `textblob` - Sentiment analysis engine

**Installation time**: 5-10 minutes depending on internet speed.

### Step 5: Download TextBlob Corpora

TextBlob requires additional language data:

```bash
python -m textblob.download_corpora
```

Downloads:
- Brown corpus (for POS tagging)
- Punkt tokenizer
- WordNet (for word definitions)

**Size**: ~60 MB

### Step 6: First Run

The first time you run the chatbot, DialoGPT will download automatically:

```bash
python chatbot.py
```

**Download progress**:
```
System: Initializing Neural Network (Downloading files if first run)...
Downloading microsoft/DialoGPT-medium...
- config.json: 100%
- pytorch_model.bin: 100% [~1.5 GB]
- tokenizer files: 100%
```

**Note**: Model is cached in:
- **Windows**: `C:\Users\YourName\.cache\huggingface\`
- **macOS/Linux**: `~/.cache/huggingface/`

This happens only once!

### Step 7: Start Chatting!

```
==================================================
🤖 AI CHATBOT ONLINE (Neural Network Mode)
Type 'quit' to exit.
==================================================

You: Hello!
[Emotion Analysis: Neutral 😐]
AI: Hi there! How can I help you today?
------------------------------
```

---

## GPU-Accelerated Installation (Optional)

For faster response times with NVIDIA GPUs.

### Step 1: Check GPU Compatibility

```bash
# Check if you have an NVIDIA GPU
nvidia-smi
```

If command not found, you don't have NVIDIA drivers installed.

### Step 2: Install CUDA Toolkit

**Windows**:
1. Download from [NVIDIA CUDA](https://developer.nvidia.com/cuda-downloads)
2. Install CUDA 11.8 or later
3. Verify: `nvcc --version`

**Linux**:
```bash
# Ubuntu/Debian
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-keyring_1.0-1_all.deb
sudo dpkg -i cuda-keyring_1.0-1_all.deb
sudo apt update
sudo apt install cuda
```

### Step 3: Install PyTorch with CUDA

Instead of `requirements.txt`, install:

```bash
# For CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Then install other dependencies
pip install transformers textblob
python -m textblob.download_corpora
```

Visit [PyTorch Get Started](https://pytorch.org/get-started/locally/) for your CUDA version.

### Step 4: Verify GPU Usage

```python
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0)}")
```

Expected output:
```
CUDA available: True
GPU: NVIDIA GeForce RTX 3060
```

---

## Troubleshooting

### Common Issues

#### Issue 1: `ModuleNotFoundError: No module named 'transformers'`

**Solution**:
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Reinstall dependencies
pip install -r requirements.txt
```

#### Issue 2: `OSError: Can't load tokenizer for 'microsoft/DialoGPT-medium'`

**Cause**: Network issue during model download

**Solution**:
```bash
# Clear cache and retry
rm -rf ~/.cache/huggingface/  # macOS/Linux
# or manually delete C:\Users\YourName\.cache\huggingface\ on Windows

python chatbot.py  # Try again
```

#### Issue 3: `RuntimeError: CUDA out of memory`

**Cause**: GPU doesn't have enough VRAM

**Solution**:
Force CPU usage:
```python
# Add to beginning of chatbot.py
import os
os.environ['CUDA_VISIBLE_DEVICES'] = ''
```

Or use smaller model:
```python
model_name = "microsoft/DialoGPT-small"  # Only 117M parameters
```

#### Issue 4: Slow response times (>10 seconds)

**Causes & Solutions**:

1. **Running on CPU**: Expected. Consider GPU installation or use smaller model.
2. **First response is slow**: Model compilation overhead. Subsequent responses faster.
3. **Long conversation**: History accumulates. Restart chatbot periodically.

#### Issue 5: `ImportError: cannot import name 'TextBlob'`

**Solution**:
```bash
pip install --upgrade textblob
python -m textblob.download_corpora
```

#### Issue 6: Permission errors on Windows

**Solution**: Run terminal as Administrator, or:
```bash
pip install --user -r requirements.txt
```

---

## Platform-Specific Notes

### Windows

- **Path Issues**: Use `python` not `python3`
- **Virtual Env**: Use `venv\Scripts\activate.bat` (not `.ps1` in PowerShell)
- **Antivirus**: Windows Defender may flag downloads. Whitelist the project folder.

### macOS

- **M1/M2 Macs**: PyTorch has ARM-optimized versions
  ```bash
  pip install torch torchvision torchaudio
  ```
- **Python Version**: Use `python3` explicitly
- **Permission**: May need `sudo` for some installations

### Linux

- **Dependencies**: May need build tools
  ```bash
  sudo apt install build-essential python3-dev
  ```
- **GPU**: NVIDIA drivers required for CUDA
- **Permissions**: Avoid using `sudo pip` (use virtual env instead)

---

## Verification

### Test Installation

Create `test_installation.py`:

```python
import sys
print(f"Python version: {sys.version}")

try:
    import torch
    print(f"✓ PyTorch {torch.__version__}")
    print(f"  CUDA available: {torch.cuda.is_available()}")
except ImportError:
    print("✗ PyTorch not installed")

try:
    import transformers
    print(f"✓ Transformers {transformers.__version__}")
except ImportError:
    print("✗ Transformers not installed")

try:
    from textblob import TextBlob
    print("✓ TextBlob installed")
    blob = TextBlob("I love this!")
    print(f"  Sentiment test: {blob.sentiment.polarity}")
except ImportError:
    print("✗ TextBlob not installed")

print("\n✓ Installation verified!")
```

Run:
```bash
python test_installation.py
```

### Expected Output

```
Python version: 3.13.0 (main, ...)
✓ PyTorch 2.1.0
  CUDA available: False
✓ Transformers 4.35.0
✓ TextBlob installed
  Sentiment test: 0.5

✓ Installation verified!
```

---

## Uninstallation

To completely remove the project:

```bash
# Deactivate virtual environment
deactivate

# Remove project directory
cd ..
rm -rf sentiment-aware-chatbot

# (Optional) Clear model cache
rm -rf ~/.cache/huggingface/
```

---

## Next Steps

After installation:

1. **Try the chatbot**: Run `python chatbot.py`
2. **Read the docs**: Check `README.md` and `ARCHITECTURE.md`
3. **Explore the code**: Understand how it works
4. **Customize**: Modify parameters in `chatbot.py`

**Need help?** Open an issue on GitHub with:
- Your OS and Python version
- Error messages (full traceback)
- Steps you've tried

Happy chatting! 🤖💬
