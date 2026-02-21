# Contributing to Sentiment-Aware Conversational AI

Thank you for your interest in contributing to this project! This document provides guidelines and instructions for contributing.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Submitting Changes](#submitting-changes)
- [Reporting Bugs](#reporting-bugs)
- [Feature Requests](#feature-requests)

## 📜 Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors, regardless of experience level, background, or identity.

### Expected Behavior

- Be respectful and constructive in discussions
- Welcome newcomers and help them get started
- Focus on what's best for the project and community
- Show empathy toward other contributors

### Unacceptable Behavior

- Harassment, discrimination, or trolling
- Publishing others' private information
- Unconstructive criticism or personal attacks

## 🚀 Getting Started

### Prerequisites

Before contributing, ensure you have:

- Python 3.13 or higher installed
- Git installed and configured
- A GitHub account
- Basic understanding of NLP concepts (helpful but not required)

### Fork and Clone

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR-USERNAME/sentiment-aware-chatbot.git
   cd sentiment-aware-chatbot
   ```
3. **Add upstream remote**:
   ```bash
   git remote add upstream https://github.com/ORIGINAL-OWNER/sentiment-aware-chatbot.git
   ```

## 🛠️ How to Contribute

There are many ways to contribute to this project:

### 1. Code Contributions

- Fix bugs
- Implement new features
- Improve performance
- Refactor existing code
- Add tests

### 2. Documentation

- Improve README or other docs
- Add code comments
- Create tutorials or examples
- Translate documentation

### 3. Testing

- Report bugs with detailed reproduction steps
- Test new features and provide feedback
- Write unit or integration tests

### 4. Design & UX

- Improve CLI interface
- Create visualizations
- Design better output formatting

## 💻 Development Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
python -m textblob.download_corpora
```

### 3. Verify Installation

```bash
python chatbot.py
# Try a test conversation
```

### 4. Run Tests (if available)

```bash
pytest tests/
```

## 📝 Coding Standards

### Python Style Guide

We follow **PEP 8** with some modifications:

- **Line Length**: Maximum 100 characters (not 79)
- **Quotes**: Use double quotes for strings
- **Imports**: Group and sort imports
  ```python
  # Standard library
  import os
  import sys
  
  # Third-party
  import torch
  from transformers import AutoModelForCausalLM
  
  # Local
  from utils import helper_function
  ```

### Code Formatting

Use **Black** for automatic formatting:

```bash
black chatbot.py --line-length 100
```

### Linting

Use **Flake8** to check for issues:

```bash
flake8 chatbot.py --max-line-length=100
```

### Documentation Strings

Use clear docstrings:

```python
def detect_emotion(text):
    """
    Analyzes the emotional tone of the input.
    
    Args:
        text (str): Input text to analyze
        
    Returns:
        str: Emotion label (e.g., "Happy 🙂")
    """
    pass
```

### Naming Conventions

- **Variables/Functions**: `snake_case`
  ```python
  user_input = "Hello"
  def detect_emotion():
  ```

- **Classes**: `PascalCase`
  ```python
  class EmotionDetector:
  ```

- **Constants**: `UPPER_SNAKE_CASE`
  ```python
  MAX_LENGTH = 1000
  MODEL_NAME = "microsoft/DialoGPT-medium"
  ```

## 🔄 Submitting Changes

### Branch Naming

Create a descriptive branch for your work:

```bash
git checkout -b feature/add-emotion-visualization
git checkout -b fix/memory-leak-issue
git checkout -b docs/improve-installation-guide
```

Prefixes:
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation changes
- `refactor/` - Code refactoring
- `test/` - Adding or modifying tests

### Commit Messages

Write clear, descriptive commit messages:

**Good Examples**:
```
Add 5-level emotion classification

Implemented granular emotion detection with thresholds
for Very Happy, Happy, Neutral, Sad, and Angry/Upset.
```

```
Fix: Prevent crash when input exceeds token limit

Added validation to truncate inputs longer than 1024 tokens
before passing to the model.
```

**Bad Examples**:
```
fixed stuff
update
changes
```

### Pull Request Process

1. **Update your fork**:
   ```bash
   git fetch upstream
   git merge upstream/main
   ```

2. **Make your changes** and commit them

3. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

4. **Create Pull Request** on GitHub:
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Fill out the PR template

5. **PR Description Template**:
   ```markdown
   ## Description
   Brief summary of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Refactoring
   
   ## Testing
   - [ ] Tested locally
   - [ ] Added/updated tests
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Documentation updated
   - [ ] No new warnings
   
   ## Related Issues
   Fixes #123
   Related to #456
   ```

6. **Review Process**:
   - Address reviewer feedback
   - Make requested changes
   - Push updates to the same branch

## 🐛 Reporting Bugs

### Before Reporting

1. **Search existing issues** to avoid duplicates
2. **Test with the latest version**
3. **Gather information** about your environment

### Bug Report Template

```markdown
## Bug Description
Clear description of the bug

## Steps to Reproduce
1. Start the chatbot
2. Enter "specific input"
3. Observe error

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- OS: Windows 11 / Ubuntu 22.04 / macOS 14
- Python Version: 3.13.0
- Dependencies: (output of `pip freeze`)

## Error Messages
\`\`\`
Paste full error traceback here
\`\`\`

## Additional Context
Screenshots, logs, or other relevant info
```

### Creating the Issue

1. Go to the **Issues** tab on GitHub
2. Click **New Issue**
3. Use the bug report template
4. Add relevant labels (bug, help wanted, etc.)

## 💡 Feature Requests

### Before Requesting

1. **Check if already requested** in existing issues
2. **Consider scope** - is it aligned with project goals?
3. **Think about implementation** - how might it work?

### Feature Request Template

```markdown
## Feature Description
Clear description of the proposed feature

## Motivation
Why is this feature needed? What problem does it solve?

## Proposed Solution
How should this feature work?

## Alternatives Considered
Other approaches you've thought about

## Additional Context
Mockups, examples from other projects, etc.
```

## 🎯 Areas Needing Contribution

Here are some areas where we'd especially appreciate help:

### High Priority

- [ ] Add unit tests for emotion detection
- [ ] Implement conversation export feature
- [ ] Create web UI using Flask/FastAPI
- [ ] Add support for multiple languages
- [ ] Improve response quality with fine-tuning

### Medium Priority

- [ ] Add emotion-specific response templates
- [ ] Implement conversation analytics
- [ ] Create Docker container for easy deployment
- [ ] Add voice input/output capabilities
- [ ] Build benchmark suite for response quality

### Documentation

- [ ] Create video tutorial
- [ ] Write blog post about the project
- [ ] Add more code examples
- [ ] Translate README to other languages
- [ ] Create troubleshooting guide

## 📚 Resources for Contributors

### Learning Resources

- **Transformers**: https://huggingface.co/docs/transformers/
- **TextBlob Documentation**: https://textblob.readthedocs.io/
- **PyTorch Tutorials**: https://pytorch.org/tutorials/
- **NLP with Python**: https://www.nltk.org/book/

### Project-Specific Resources

- [Architecture Documentation](ARCHITECTURE.md) - Deep dive into system design
- [API Documentation](docs/api.md) - Code reference
- [Usage Examples](docs/usage.md) - Advanced usage patterns

## 🤝 Getting Help

If you need help with your contribution:

1. **Check the documentation** first
2. **Ask in issues** with the "question" label
3. **Join discussions** on GitHub Discussions (if enabled)
4. **Be specific** about what you need help with

## 🏆 Recognition

Contributors will be:

- Added to the README contributors section
- Mentioned in release notes for significant contributions
- Given credit in any publications or presentations about the project

## 📄 License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

---

## Thank You! 🙏

Every contribution, no matter how small, helps make this project better. We appreciate your time and effort!

**Questions?** Open an issue with the "question" label and we'll be happy to help.
