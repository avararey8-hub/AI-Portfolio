import json
from pathlib import Path

from django.db import migrations


def seed_projects(apps, schema_editor):
    Project = apps.get_model('projects', 'Project')
    projects = Project.objects.using(schema_editor.connection.alias)
    if projects.exists():
        return

    seed_file = Path(__file__).with_name('portfolio_projects.json')
    for entry in json.loads(seed_file.read_text(encoding='utf-8')):
        projects.create(pk=entry['pk'], **entry['fields'])

    # Explicit IDs keep the homepage selections stable. Reset PostgreSQL's
    # sequence so new projects receive IDs above the imported records.
    connection = schema_editor.connection
    from django.core.management.color import no_style

    for sql in connection.ops.sequence_reset_sql(no_style(), [Project]):
        schema_editor.execute(sql)


class Migration(migrations.Migration):
    dependencies = [('projects', '0002_contactmessage')]
    operations = [migrations.RunPython(seed_projects, migrations.RunPython.noop)]
