import os
import django
import random
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from issues.models import Issue, Poll, PollOption
from projects.models import Project
from core.models import Ward, User

def run_mass_seed():
    ward1 = Ward.objects.get(number=1)
    citizen1 = User.objects.get(username='citizen1')
    
    # Categories
    cats = ['ROADS', 'WATER', 'STREET_LIGHTS', 'WASTE', 'DRAINAGE']
    priorities = ['LOW', 'MEDIUM', 'HIGH']
    statuses = ['NEW', 'PENDING', 'IN_PROGRESS', 'COMPLETED']
    
    # 1. Mass Issue Seeding (41 Issues)
    print("Seeding 41 Issues...")
    for i in range(41):
        lat = 12.9716 + (random.uniform(-0.02, 0.02))
        lng = 77.5946 + (random.uniform(-0.02, 0.02))
        Issue.objects.create(
            title=f"Civic Issue #{1000 + i}: {random.choice(['Leak', 'Pothole', 'Lighting', 'Garbage'])}",
            description=f"Automated diagnostic report for sector {random.randint(1, 10)}. AI Vision verified intensity level {random.randint(1, 10)}.",
            category=random.choice(cats),
            priority=random.choice(priorities),
            latitude=lat,
            longitude=lng,
            address=f"Corridor {i}, Ward 1",
            ward=ward1,
            status=random.choice(statuses),
            reported_by=citizen1
        )
    
    # 2. Mass Project Seeding (30 Projects)
    print("Seeding 30 Projects...")
    project_cats = ['INFRASTRUCTURE', 'UTILITIES', 'HEALTHCARE', 'EDUCATION', 'ENVIRONMENT']
    for i in range(30):
        Project.objects.create(
            title=f"Urban Upgrade #{500 + i}: {random.choice(['Smart Grid', 'Greenway', 'Solar Node', 'Water Recap'])}",
            description=f"Strategic infrastructure improvement for long-term sustainability. Allocated budget: ₹{random.randint(5, 50)}M.",
            ward=ward1,
            category=random.choice(project_cats),
            total_budget=random.randint(1000000, 50000000),
            spent_amount=random.randint(0, 1000000),
            status=random.choice(['PLANNED', 'ONGOING', 'COMPLETED']),
            start_date=timezone.now().date() - timedelta(days=random.randint(1, 365)),
            expected_end_date=timezone.now().date() + timedelta(days=random.randint(30, 365)),
            progress_percentage=random.randint(0, 100)
        )
    
    print("Mass Seeding Completed: 41 Issues, 30 Projects.")

if __name__ == "__main__":
    run_mass_seed()
