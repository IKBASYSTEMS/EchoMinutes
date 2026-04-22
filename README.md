# EchoMinutes AI

EchoMinutes AI is a professional, privacy-focused, and completely offline tool designed to transform meeting recordings into concise, structured Minutes of Meeting (MoM). By leveraging AI models locally, EchoMinutes ensures that sensitive conversations never leave your local environment.

---

## Features

- **100% Offline:** No internet connection is required after the initial setup, ensuring complete data privacy.
- **Automatic Transcription:** Utilizes OpenAI's Whisper model for high-accuracy speech-to-text conversion.
- **Specialized Summarization:** Employs a specialized BART model (MEETING_SUMMARY) optimized for meeting transcriptions.
- **Streamlit Interface:** A clean, functional dashboard for simple file uploads and result visualization.
- **Local Export:** Save generated minutes directly to a text file for easy distribution.

---

## Technical Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | Streamlit |
| **Speech-to-Text** | OpenAI Whisper (Small) |
| **Summarization** | BART (knkarthick/MEETING_SUMMARY) |
| **Backend Logic** | Python, Transformers, PyTorch |

---

## Installation and Setup

### Prerequisites

- Python 3.8 or higher
- FFmpeg (essential for audio processing)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/echominutes-ai.git
   cd echominutes-ai
   ```

2. **Initialize a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

### Application Execution

To launch the Streamlit application, run the following command:
```bash
streamlit run app.py
```

Access the interface via `http://localhost:8501`.

---

## System Workflow

```mermaid
graph TD
    A[Upload Audio File] --> B[Whisper ASR Model]
    B --> C[Text Transcript Output]
    C --> D[BART Summarizer]
    D --> E[Structured Minutes of Meeting]
    E --> F[Export to Text File]
```

---

## Project Organization

- `app.py`: Main application script and UI configuration.
- `utils.py`: Core logic for AI model pipelines and processing.
- `requirements.txt`: Environment dependencies.

---

## License

This project is released under the MIT License.
