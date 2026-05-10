# AI Research Pipeline

An intelligent multi-agent research system powered by LangChain and Groq LLM that automates the process of gathering, analyzing, and synthesizing research information.

## 🎯 Project Overview

This project implements an end-to-end research automation pipeline that combines multiple AI agents to conduct comprehensive research on any topic. It leverages LangChain agents, Groq's powerful LLM, and web scraping to deliver detailed, structured research reports with critical evaluation.

## ✨ Features

- **Multi-Agent Architecture**: Uses specialized agents for different research tasks
  - Search Agent: Finds recent and reliable information using Tavily search
  - Read Agent: Scrapes URLs for deeper, detailed content
  - Writer Chain: Generates structured, professional research reports
  - Critic Chain: Evaluates and provides feedback on reports

- **Intelligent Research Workflow**: 
  1. Searches the web for relevant information
  2. Scrapes the most relevant URLs for detailed content
  3. Synthesizes findings into structured reports
  4. Evaluates reports with constructive criticism

- **Beautiful UI**: Streamlit-based interface with modern, responsive design and real-time progress tracking

- **Comprehensive Report Generation**: Includes introduction, key findings, conclusions, and source citations

## 🛠️ Technology Stack

- **LangChain**: Multi-agent orchestration and LLM integration
- **Groq LLM**: High-performance language model (llama-3.3-70b-versatile)
- **Tavily**: Web search API for reliable information gathering
- **BeautifulSoup4**: HTML parsing and web scraping
- **Streamlit**: Interactive web application framework
- **Python**: Core programming language

## 📋 Requirements

- Python 3.8+
- Groq API Key
- Tavily API Key

## 🚀 Getting Started

### Prerequisites

Ensure you have Python 3.8 or higher installed on your system.

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/ai-research-pipeline.git
   cd ai-research-pipeline
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**:
   - **Windows**:
     ```bash
     .venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   Create a `.env` file in the project root directory and add your API keys:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   TAVILY_API_KEY=your_tavily_api_key_here
   ```

### Running the Application

#### Command Line Mode
Run the research pipeline from the terminal:
```bash
python pipeline.py
```
You'll be prompted to enter a research topic, and the pipeline will generate a comprehensive report.

#### Streamlit Web Interface
Launch the interactive web application:
```bash
streamlit run app.py
```
Then open your browser and navigate to `http://localhost:8501`

## 📂 Project Structure

```
ai-research-pipeline/
├── app.py                  # Streamlit web interface
├── agents.py              # LangChain agent definitions
├── pipeline.py            # Research pipeline orchestration
├── tools.py               # Web scraping and search tools
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables (create locally)
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## 🔧 How It Works

### Research Pipeline Flow

1. **Search Phase**: The search agent queries the web using Tavily for recent, reliable information about your topic
2. **Content Extraction**: The read agent scrapes the most relevant URL to gather deeper, detailed content
3. **Report Generation**: The writer chain synthesizes search results and scraped content into a structured, professional report with:
   - Introduction
   - Key Findings
   - Conclusions
   - Source citations
4. **Critical Review**: The critic chain evaluates the report and provides:
   - Quality score (out of 10)
   - Identified strengths
   - Areas for improvement
   - Final verdict

### Key Components

- **agents.py**: Defines the search agent, read agent, writer chain, and critic chain using LangChain
- **tools.py**: Implements web scraping tools (Tavily API integration and BeautifulSoup URL scraping)
- **pipeline.py**: Orchestrates the entire workflow, managing state and execution flow
- **app.py**: Provides an interactive Streamlit interface for the research system

## 📚 Dependencies

Key libraries included:
- `langchain` & `langchain-core`: Agent and chain framework
- `langchain-groq`: Groq LLM integration
- `tavily-python`: Web search functionality
- `beautifulsoup4`: HTML parsing
- `requests`: HTTP library for web scraping
- `streamlit`: Web UI framework
- `python-dotenv`: Environment variable management
- `rich`: Enhanced terminal output formatting
- `pandas`: Data manipulation
- `pydantic`: Data validation

## 🔐 Security Notes

- Never commit your `.env` file with API keys to version control
- Store API keys securely in environment variables
- The `.gitignore` file prevents accidental exposure of sensitive files

## 🚨 Troubleshooting

- **API Key Errors**: Ensure your `.env` file is in the project root and keys are valid
- **Import Errors**: Make sure all dependencies are installed: `pip install -r requirements.txt`
- **Scraping Issues**: Some websites may have anti-scraping measures; the tool handles errors gracefully


## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.


---

**Happy Researching!** 🔬
