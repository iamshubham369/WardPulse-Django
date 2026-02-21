import os
import django
from django.template.loader import render_to_string
from django.test import RequestFactory

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

factory = RequestFactory()
request = factory.get('/feed/')

# Mock an authenticated user
from core.models import User
request.user = User.objects.first()

try:
    print("Testing template rendering for feed.html...")
    content = render_to_string('issues/feed.html', request=request)
    print("Template rendered successfully.")
except Exception as e:
    import traceback
    traceback.print_exc()
