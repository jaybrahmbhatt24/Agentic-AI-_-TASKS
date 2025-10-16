# 🤖 Agentic AI Projects Collection

A comprehensive collection of AI-powered Python applications demonstrating various agent-based systems and integrations with modern AI APIs.

## 📋 Table of Contents

- [Overview](#overview)
- [Projects](#projects)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Keys](#api-keys)
- [Contributing](#contributing)

## 🎯 Overview

This repository contains 5 distinct AI agent projects showcasing different applications of large language models (LLMs) and AI integrations:

1. **Product Information Agent** - Simple product data extraction
2. **LLM Comparative Study** - System prompt analysis tool
3. **Web Search Agent** - Google Search + LLM integration
4. **AI Appointment Scheduler** - Booking system with Streamlit UI
5. **RAG System** - PDF-based Retrieval-Augmented Generation

## 🚀 Projects

### 1. Product Information Agent (`1_Agent.py`)

**Description**: A simple AI agent that extracts product information using the Groq API.

**Features**:
- Product data extraction in JSON format
- Structured output for name, price, availability, and rating
- Uses Groq's GPT model for intelligent responses

**Usage**:
```bash
python 1_Agent.py
```

### 2. LLM Comparative Study (`2_Task.py`)

**Description**: Streamlit web application that compares LLM responses with and without system prompts.

**Features**:
- Side-by-side response comparison
- Interactive prompt input
- System prompt effectiveness demonstration
- Real-time response generation

**Usage**:
```bash
streamlit run 2_Task.py
```
**Access**: http://localhost:8501

### 3. Web Search Agent (`3_WebSearch_Agent.py`)

**Description**: Advanced web search agent combining Google Search API with LLM responses.

**Features**:
- Real-time web search using SerpApi
- Intelligent response synthesis from search results
- Structured prompt engineering
- Top 5 search result processing

**Usage**:
```bash
python 3_WebSearch_Agent.py
```

### 4. AI Appointment Scheduler (`Booking_Agent.py`)

**Description**: Beautiful Streamlit web application for AI-powered appointment booking.

**Features**:
- Dark theme UI with modern styling
- Form-based appointment booking
- Real-time appointment confirmation
- Integration with Groq API for natural language processing
- Appointment summary display

**Usage**:
```bash
streamlit run Booking_Agent.py
```
**Access**: http://localhost:8501

### 5. RAG System (`RAG.py`)

**Description**: Retrieval-Augmented Generation system for PDF document analysis with Flask web interface.

**Features**:
- PDF text extraction and chunking
- Vector similarity search using sentence transformers
- Interactive web interface for file upload and querying
- Real-time question answering based on PDF content
- Modern HTML/CSS/JavaScript frontend

**Usage**:
```bash
python RAG.py
```
**Access**: http://localhost:5000

## 🛠️ Prerequisites

- Python 3.8+
- pip (Python package manager)

## 📦 Installation

1. **Clone the repository**:
```bash
git clone <repository-url>
cd agentic-ai-projects
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

### Required Packages:
```
flask==2.3.3
streamlit==1.28.1
groq==0.4.1
PyPDF2==3.0.1
sentence-transformers==2.2.2
numpy==1.24.3
scikit-learn==1.3.0
serpapi==0.1.5
```

## 🎯 Usage

Each project can be run independently. Make sure to:

1. Set up your API keys (see [API Keys](#api-keys) section)
2. Run the specific Python file for the project you want to use
3. Access the web interface if applicable

## 📁 Project Structure

```
agentic-ai-projects/
│
├── 1_Agent.py              # Product information agent
├── 2_Task.py               # LLM comparative study (Streamlit)
├── 3_WebSearch_Agent.py    # Web search agent
├── Booking_Agent.py        # Appointment scheduler (Streamlit)
├── RAG.py                  # PDF RAG system (Flask)
├── index.html             # Frontend for RAG system
├── agentic ai.pdf         # Sample PDF for testing RAG
└── README.md              # This file
```

## 🔑 API Keys

### Required API Keys:

1. **Groq API Key**:
   - Get from: https://console.groq.com/
   - Used by: All projects (1_Agent.py, 2_Task.py, 3_WebSearch_Agent.py, Booking_Agent.py, RAG.py)

2. **SerpApi Key** (for web search):
   - Get from: https://serpapi.com/
   - Used by: 3_WebSearch_Agent.py

### Setting API Keys:

**Option 1: Environment Variables (Recommended)**
```bash
export GROQ_API_KEY="your_groq_api_key"
export SERPAPI_KEY="your_serpapi_key"
```

**Option 2: Direct replacement in code**
- Open the respective Python files
- Replace the placeholder API keys with your actual keys

⚠️ **Security Note**: Never commit API keys to version control. Use environment variables for production deployments.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is for educational purposes. Please ensure you comply with the terms of service of all APIs used.

## 🆘 Support

If you encounter issues:
1. Check that all API keys are correctly set
2. Ensure all dependencies are installed
3. Verify you're using compatible Python version (3.8+)
4. Check the console for specific error messages

## 🎓 Learning Outcomes

This collection demonstrates:
- AI agent development patterns
- API integration (Groq, SerpApi)
- Web framework usage (Flask, Streamlit)
- RAG system implementation
- Modern UI development for AI applications
- Prompt engineering techniques

---

**Happy coding! 🚀**
