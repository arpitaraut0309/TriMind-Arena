# TriMind – Multi-Agent AI Arena

**One question. Three AI perspectives. One synthesized answer.**

TriMind is a multi-agent AI application built with Python and Streamlit. It uses three specialized AI agents to approach a user's question from different perspectives, compares their responses, evaluates their quality, and generates one consolidated answer.

The goal is to make AI responses more thoughtful, balanced, and useful by combining multiple perspectives instead of relying on a single AI response.

## Features

- **Three Specialized AI Agents**
  - Expert Agent – Provides an informed and direct response.
  - Critical Thinker – Examines the question critically and identifies important considerations.
  - Practical Solver – Focuses on actionable and practical solutions.

- **AI Moderator:** Compares the three responses, identifies common points and meaningful differences, and summarizes their strengths.

- **AI Judge:** Evaluates the agents using criteria such as correctness, relevance, reasoning, practical usefulness, and completeness.

- **Final AI Synthesis:** Combines the strongest supported insights into one clear answer.

- **Conversational Interface:** Allows users to ask follow-up questions with session-based conversation context.

- **Explore Agent Perspectives:** Lets users inspect individual agent responses.

- **Why This Answer?:** Provides a summary of the moderator's comparison and the judge's evaluation.

- **Session Results:** Keeps track of the conversation and provides a downloadable transcript.

## How TriMind Works

A user submits a question, and the system follows a multi-agent workflow:

1. The question and available conversation context are passed to three specialized agents.
2. The agents independently generate their responses.
3. The Moderator compares the responses.
4. The Judge evaluates the responses using predefined criteria.
5. The Final Synthesis Agent combines the strongest insights.
6. The consolidated answer is displayed to the user.

## System Architecture

```text
             USER QUESTION
                   |
                   v
          CONVERSATION CONTEXT
                   |
          +--------+--------+
          |        |        |
          v        v        v
       EXPERT   CRITICAL  PRACTICAL
       AGENT    THINKER   SOLVER
          |        |        |
          +--------+--------+
                   |
                   v
             AI MODERATOR
                   |
                   v
               AI JUDGE
                   |
                   v
            FINAL SYNTHESIS
                   |
                   v
             FINAL ANSWER
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web interface |
| Google Gemini API | AI-powered response generation |
| Google Gen AI SDK | Communication with Gemini models |
| Python ThreadPoolExecutor | Parallel execution of the three agents |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
TriMind/
│
├── app.py              # Streamlit application and UI
├── agents.py           # Specialized AI agents
├── judges.py           # Moderator, Judge and final synthesis
├── database.py         # Database-related functionality
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment configuration
├── .gitignore          # Files excluded from Git
└── README.md           # Project documentation
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/arpitaraut0309/TriMind-Arena.git
cd TriMind-Arena
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a `.env` file in the project root directory and add:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.1-flash-lite
```

Replace the placeholder with your own API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Current Limitations

- Conversation memory is session-based and is not permanently stored.
- Response generation depends on Gemini API availability and usage limits.
- AI-generated evaluations are not a guarantee of factual correctness.
- The application currently uses a sequential evaluation and synthesis workflow after the three initial agents respond in parallel.

## Future Improvements

- Persistent conversation history.
- Additional AI models and agent customization.
- Improved error handling and API reliability.
- More advanced agent evaluation.
- Public cloud deployment.
- Performance and response-cost optimization.

## Author

**Arpita Raut**

B.Tech – Computer Science and Engineering

GitHub: [arpitaraut0309](https://github.com/arpitaraut0309)

---

*TriMind – Bringing multiple AI perspectives together to generate more useful answers.*
