import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from issues.models import Issue

issues = Issue.objects.all().order_by('-created_at')
print(f"Total issues in database: {issues.count()}")
print("-" * 50)

for i in issues[:15]:
    ward_name = i.ward.name if i.ward else 'No Ward'
    reporter = i.reported_by.username if i.reported_by else 'Anonymous'
    print(f"[{i.status} | {i.created_at.strftime('%Y-%m-%d %H:%M')}] {i.title}")
    print(f"   Ward: {ward_name} | Reported by: {reporter}")
    desc = i.description
    if len(desc) > 80:
        desc = desc[:77] + "..."
    print(f"   -> {desc}")
    print("-" * 50)
