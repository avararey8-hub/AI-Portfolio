from django.db import migrations


def add_job_search_project(apps, schema_editor):
    Project = apps.get_model('projects', 'Project')
    Project.objects.using(schema_editor.connection.alias).get_or_create(
        title='LangChain Job Search Agent',
        defaults={
            'category': 'AI Agents & Workflow Automation',
            'summary': (
                'A conversational AI agent that searches Adzuna for job openings '
                'and saves new listings to Google Sheets.'
            ),
            'business_problem': (
                'Job seekers repeat similar searches across sessions and manually track '
                'promising listings. This workflow brings searching, refining, and saving '
                'results into one conversation.'
            ),
            'tools_used': (
                'Python, LangChain, OpenAI, Adzuna Jobs API, Google Sheets, '
                'gspread, LangGraph, and SQLite.'
            ),
            'key_features': (
                'Searches listings by role, location, and optional minimum salary.\n'
                'Retains search filters across follow-up questions and can fetch more results.\n'
                'Saves new listings to Google Sheets and skips previously saved job IDs.\n'
                'Returns application links and labels estimated or missing salary information.'
            ),
            'contribution': (
                'Built a command-line workflow that connects a LangChain agent to an '
                'Adzuna search tool, Google Sheets, and SQLite session memory. Added '
                'mocked tests for search and spreadsheet handling.'
            ),
            'challenges': (
                'A technical challenge was keeping results grounded across follow-up requests '
                'and separate API failures. The workflow carries forward the search filters, '
                'uses the listing data returned by Adzuna, and still shows jobs if saving fails.'
            ),
            'lessons_learned': (
                'This project illustrates how tool input validation, conversation memory, '
                'and separate error handling make an agent more reliable. It also shows why '
                'keyword matches and estimated salary data should be described accurately.'
            ),
            'image': 'projects/langchain-job-search-workflow.png',
        },
    )


class Migration(migrations.Migration):
    dependencies = [('projects', '0003_seed_portfolio_projects')]
    operations = [migrations.RunPython(add_job_search_project, migrations.RunPython.noop)]
