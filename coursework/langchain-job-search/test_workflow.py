"""Offline checks: no real credentials or external requests required."""

import os
import unittest
from unittest.mock import MagicMock, patch

import main


class WorkflowTests(unittest.TestCase):
    @patch.dict(os.environ, {"ADZUNA_APP_ID": "test", "ADZUNA_APP_KEY": "test"})
    @patch.object(main, "save_jobs", side_effect=FileNotFoundError)
    @patch.object(main.requests, "get")
    def test_search_preserves_jobs_when_sheets_fails(self, get, save):
        get.return_value.ok = True
        get.return_value.json.return_value = {"count": 1, "results": [{
            "id": "123", "title": "<b>Junior Analyst</b>",
            "company": {"display_name": "Example"}, "description": "Analyze data",
            "salary_is_predicted": "1", "redirect_url": "https://example.com/job",
        }]}
        result = main.search_jobs.invoke({"job_title": "analyst", "country": "us",
                                          "location": "Chicago", "experience": "junior"})
        self.assertEqual(result["jobs"][0]["title"], "Junior Analyst")
        self.assertIsNone(result["jobs"][0]["salary_min"])
        self.assertEqual(result["jobs"][0]["salary_predicted"], "Yes")
        self.assertIn("Save failed", result["sheet_status"])
        self.assertEqual(get.call_args.kwargs["params"]["what_phrase"], "junior")

    @patch.dict(os.environ, {"GOOGLE_APPLICATION_CREDENTIALS": "test.json",
                             "GOOGLE_SHEET_ID": "test"})
    @patch.object(main.gspread, "service_account")
    def test_duplicate_jobs_are_not_appended(self, authenticate):
        sheet = MagicMock()
        authenticate.return_value.open_by_key.return_value.worksheet.return_value = sheet
        sheet.row_values.return_value = main.HEADERS
        sheet.col_values.return_value = ["Job ID", "us:123"]
        added = main.save_jobs([{"id": "us:123"}], "analyst", "junior")
        self.assertEqual(added, 0)
        sheet.append_rows.assert_not_called()

    def test_agent_and_checkpointer_construct_without_network(self):
        with main.SqliteSaver.from_conn_string(":memory:") as memory:
            agent = main.create_agent(
                model=main.ChatOpenAI(model="gpt-4.1-mini", api_key="offline-test"),
                tools=[main.search_jobs], checkpointer=memory,
            )
            self.assertIsNotNone(agent)


if __name__ == "__main__":
    unittest.main()
