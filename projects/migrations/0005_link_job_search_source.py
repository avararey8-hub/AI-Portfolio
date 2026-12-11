from django.db import migrations


def link_job_search_source(apps, schema_editor):
    Project = apps.get_model('projects', 'Project')
    projects = Project.objects.using(schema_editor.connection.alias)
    projects.filter(title='LangChain Job Search Agent', github_link='').update(
        github_link=(
            'https://github.com/avararey8-hub/AI-Portfolio/tree/main/'
            'coursework/langchain-job-search'
        ),
    )


class Migration(migrations.Migration):
    dependencies = [('projects', '0004_add_langchain_job_search')]
    operations = [migrations.RunPython(link_job_search_source, migrations.RunPython.noop)]
