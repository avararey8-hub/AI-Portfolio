# AI Job Search Agent

Workflow: your message → OpenAI/LangChain → Adzuna → Google Sheets → reply.

## Setup (Windows)

1. Open a terminal in this project folder.
2. Use Python 3.11 or newer.
3. Create a virtual environment and install dependencies:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and replace the `your_...` placeholders:
   - OpenAI: create an API key at https://platform.openai.com/api-keys and
     configure API billing. API usage is billed to your API account.
   - Adzuna: register at https://developer.adzuna.com/ for an app ID and app key.
   - Google Sheet: copy the ID between `/d/` and `/edit` in the sheet URL.
5. In https://console.cloud.google.com/, create/select a project and enable
   Google Sheets API and Google Drive API. Create a service account under
   IAM & Admin → Service Accounts. Open its Keys tab → Add key → Create new key
   → JSON. Save the downloaded file as `service_account.json`.
   This file must come from Google; the project cannot generate Google credentials.
6. Share the spreadsheet with that JSON file's `client_email` as an Editor.
7. Run from this folder:

   ```powershell
   .\.venv\Scripts\python.exe main.py
   ```

## Try it

```text
Find 5 junior data analyst jobs in Chicago.
Search in Boston instead.
Show me more jobs with the same filters.
Which of those have salaries listed?
/quit
```

The program creates an AI Job Results worksheet and skips job IDs already saved.
Memory is stored in `memory.sqlite`. Restarting resumes the
CHAT_SESSION configured in .env. Use `/session NAME` to start or revisit a
different conversation. A new name also helps keep long conversations manageable.

Experience matching uses a keyword phrase, not a verified seniority field.
Descriptions are Adzuna snippets. Salary figures are in local currency and
predicted figures are marked. A successful search still displays jobs if saving fails.
Credentials are private: do not commit .env or service_account.json.

## Troubleshooting

- Setup needed: replace the named .env placeholder and save the file.
- Spreadsheet not found: check the ID and service account Editor sharing.
- Google save failure: verify both APIs are enabled and the downloaded JSON is valid.
- OpenAI quota: check API billing and usage limits.
- Module not found: select the workspace .venv interpreter and install requirements.
- Adzuna HTTP error: verify app ID/key, country code, and API quota.

## Offline tests

After installing dependencies, run this from the project folder:

```powershell
.\.venv\Scripts\python.exe -m unittest -v test_workflow
```

The tests use mocks and do not require API keys or a spreadsheet.

## References

- https://docs.langchain.com/oss/python/langchain/quickstart
- https://docs.langchain.com/oss/python/integrations/chat/openai
- https://developer.adzuna.com/activedocs
- https://docs.gspread.org/en/latest/oauth2.html
