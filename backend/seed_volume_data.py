import os
import django
import random
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from core.models import User, Ward
from issues.models import Issue
from projects.models import Project

def seed():
    print("Starting mass data seeding with corrected fields...")
    
    # Get initial data
    wards = list(Ward.objects.all())
    if not wards:
        print("Error: Seed wards first!")
        return
        
    authorities = list(User.objects.filter(role='AUTHORITY'))
    citizens = list(User.objects.filter(role='CITIZEN'))
    
    if not authorities or not citizens:
        print("Error: Seed users first!")
        return

    # 1. Seed 40 Issues
    # Mapping to Issue.CATEGORY_CHOICES
    issue_categories = ['ROADS', 'WATER', 'STREET_LIGHTS', 'WASTE', 'DRAINAGE', 'OTHERS']
    issue_titles = [
        "Major Pothole on Main St", "Broken Water Main", "Streetlight flickering", 
        "Illegal dumping near park", "Late night construction noise", "Vandalism reported",
        "Overgrown vegetation", "Blocked drainage pipe", "Traffic signal error",
        "Public bench damaged", "Littering in ward 3", "Footpath tiling broken"
    ]
    
    print(f"Seeding 40 Issues...")
    for i in range(40):
        Issue.objects.create(
            reported_by=random.choice(citizens),
            ward=random.choice(wards),
            category=random.choice(issue_categories),
            title=f"{random.choice(issue_titles)} #{i+1}",
            description="Automated report generated for system stress testing and UI verification.",
            status=random.choice(['NEW', 'PENDING', 'IN_PROGRESS', 'COMPLETED']),
            priority=random.choice(['LOW', 'MEDIUM', 'HIGH']),
            latitude=12.9716 + (random.random() - 0.5) * 0.05,
            longitude=77.5946 + (random.random() - 0.5) * 0.05,
            address=f"Location Point {i+1}, Ward {random.randint(1, 10)}"
        )

    # 2. Seed 30 Projects
    # Mapping to Project.CATEGORY_CHOICES
    project_categories = ['INFRASTRUCTURE', 'UTILITIES', 'HEALTHCARE', 'EDUCATION', 'ENVIRONMENT', 'OTHERS']
    project_titles = [
        "Road Resurfacing", "Pipe Replacement", "Grid Upgrade", "CCTV Installation",
        "Smart Waste Bin Deployment", "Solar Light Installation", "Park Renewal"
    ]
    
    print("Seeding 30 Projects...")
    for i in range(30):
        budget = random.randint(50000, 5000000)
        Project.objects.create(
            lead_authority=random.choice(authorities),
            ward=random.choice(wards),
            title=f"{random.choice(project_titles)} Phase {random.randint(1, 5)}",
            description="Active urban infrastructure project managed via WardPulse Zenith protocols.",
            status=random.choice(['PLANNED', 'ONGOING', 'ON_HOLD', 'COMPLETED']),
            category=random.choice(project_categories),
            total_budget=budget,
            spent_amount=random.randint(0, budget),
            progress_percentage=random.randint(0, 100),
            start_date=timezone.now().date() - timedelta(days=random.randint(0, 100)),
            expected_end_date=timezone.now().date() + timedelta(days=random.randint(30, 365))
        )

    print("Successfully seeded 40 Issues and 30 Projects.")

if __name__ == "__main__":
    seed()
