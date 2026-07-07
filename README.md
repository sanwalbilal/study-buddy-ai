# Study Buddy AI

Study Buddy AI is a Streamlit-based quiz generator that uses Groq LLMs to create study questions on demand. Users can choose between multiple choice and fill-in-the-blank formats, set a topic, difficulty level, and number of questions, then take the quiz and save results.

## Features

- Generate quiz questions from an LLM via the Groq API
- Support for:
  - Multiple Choice questions
  - Fill in the Blank questions
- Interactive Streamlit UI for quiz generation and answering
- Quiz scoring with per-question feedback
- Save quiz results to `results/` as CSV

## Requirements

- Python 3.10+ recommended
- `pip` package manager
- Groq API key

## Install

1. Clone or download the repository.
2. Create and activate a virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies.

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root with your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

The application uses these settings from `src/config/settings.py`:

- `GROQ_API_KEY`
- `MODEL_NAME` (default: `llama-3.1-8b-instant`)
- `TEMPERATURE` (default: `0.9`)
- `MAX_RETRIES` (default: `3`)

## Run the app

From the repository root, run:

```bash
python application.py
```

If you prefer Streamlit directly, you can also run:

```bash
streamlit run src/prompts/templates.py
```

## Usage

1. Open the app in your browser when Streamlit starts.
2. Use the sidebar to select:
   - Question type
   - Topic
   - Difficulty
   - Number of questions
3. Click `Generate Quiz`.
4. Answer the quiz questions.
5. Click `Submit Quiz` to evaluate.
6. Optionally, click `Save Results` to export the quiz report as CSV.

## Project structure

- `application.py` - main launch entrypoint for the app
- `src/prompts/templates.py` - Streamlit UI and quiz workflow
- `src/generator/question_generator.py` - LLM question generation logic
- `src/llm/groq_client.py` - Groq LLM client setup
- `src/models/question_schemas.py` - Pydantic schemas for question output
- `src/utils/helpers.py` - quiz state management, result saving, and rerun helper
- `src/config/settings.py` - environment and app settings
- `results/` - saved quiz result CSV files

## Notes

- The app expects the LLM response to be parseable JSON using Pydantic models.
- Generated results are saved automatically into the `results/` directory.

## License

This project does not include a license file. Add one if you want to share or distribute it.
