#  Meeting Summarizer

A **Streamlit-based AI-powered tool** that converts meeting videos into concise, structured summaries. This project uses **Groq Whisper** for transcription and **Groq Llama** for summarization, making it easy to turn long discussions into actionable insights.


##  Features

*  Extracts audio from video files.
*  Transcribes speech to text with **Groq Whisper**.
*  Generates summaries with **Groq Llama**.
*  Clean and interactive **Streamlit UI**.
*  Works with any meeting recording (MP4, etc.).


##  Project Structure

```bash
meeting_summarizer/
│── app.py                 # Main Streamlit app (UI)
│── utils/
│   ├── extractor.py        # Video → Audio extraction
│   ├── transcriber.py      # Groq Whisper transcription
│   └── summarizer.py       # Groq Llama summarization
│── data/
│   ├── Meeting_Video.mp4   # Example input file
│── requirements.txt        # Dependencies
│── venv/                   # Virtual environment (ignored in Git)
│── README.md               # Project documentation
```

##  Usage

Upload a **meeting video file**, and the app will:

1. Extract audio
2. Transcribe speech to text
3. Generate a structured summary


##  Example Output

**Input:** `Meeting_Video.mp4`
**Output Summary:**

* Discussed project milestones
* Assigned tasks to team members
* Planned next sprint for product launch


##  Tech Stack

* [Python](https://www.python.org/)
* [Streamlit](https://streamlit.io/)
* [Groq Whisper](https://groq.com/) – Speech-to-text
* [Groq Llama](https://groq.com/) – Summarization



##  Contributing

Contributions, issues, and feature requests are welcome!
Feel free to fork this repo and submit a pull request.


