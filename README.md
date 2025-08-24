#  Meeting Summarizer

A **Streamlit-based AI-powered tool** that converts meeting videos into concise, structured summaries. This project uses **Groq Whisper** for transcription and **Groq Llama** for summarization, making it easy to turn long discussions into actionable insights.


##  Features

*  Extracts audio from video files.
*  Transcribes speech to text with **Groq Whisper**.
*  Generates summaries with **Groq Llama**.
*  Clean and interactive **Streamlit UI**.
*  Works with any meeting recording (MP4, etc.).

##  Project Structure

```
meeting_summarizer/
│── app.py                 # Main Streamlit app (UI)
│── utils/
│   ├── extractor.py        # Video → Audio extraction
│   ├── transcriber.py      # Groq Whisper transcription
│   └── summarizer.py       # Groq Llama summarization
│── data/
│   ├── Meeting_Video.mp4   # Example input file
│── requirements.txt        # Dependencies
│── .env                    # API keys and environment variables
│── README.md
```

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/meeting_summarizer.git
   cd meeting_summarizer
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory with your API keys:

   ```
   GROQ_API_KEY=your_groq_api_key
   ```

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Then open your browser at [http://localhost:8501](http://localhost:8501).


## Example Output

**Input:** `Meeting_Video.mp4`
**Output Summary:**

* Discussed project milestones
* Assigned tasks to team members
* Planned next sprint for product launch


## Tech Stack

* [Python](https://www.python.org/)
* [Streamlit](https://streamlit.io/)
* [Groq Whisper](https://groq.com/) – Speech-to-text
* [Groq Llama](https://groq.com/) – Summarization


## Contributing

Contributions, issues, and feature requests are welcome!
Feel free to fork this repo and submit a pull request.


