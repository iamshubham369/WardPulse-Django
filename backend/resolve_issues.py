import os
import sys
import django
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from issues.models import Issue

# Get the latest 5 issues that are not completed
issues = Issue.objects.exclude(status='COMPLETED').order_by('-created_at')[:5]

resolutions = []
for issue in issues:
    issue.status = 'COMPLETED'
    issue.completed_at = timezone.now()
    issue.save()
    resolutions.append(f"Marked '{issue.title}' as COMPLETED.")

print(f"Successfully resolved {len(resolutions)} issues:")
for r in resolutions:
    print(r)
