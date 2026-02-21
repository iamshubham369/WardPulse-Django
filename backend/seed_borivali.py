import os
import django
import random
from datetime import timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from core.models import Ward, User
from issues.models import Issue
from projects.models import Project

def seed_borivali():
    print("Seeding Borivali Ward...")
    
    # Create Ward
    ward, created = Ward.objects.get_or_create(
        number=404,
        defaults={
            'name': 'Borivali West',
            'center_lat': 19.2317,
            'center_lng': 72.8464,
            'boundary_coordinates': {
                "type": "Polygon",
                "coordinates": [[
                    [72.83, 19.22], [72.86, 19.22], [72.86, 19.24], [72.83, 19.24], [72.83, 19.22]
                ]]
            }
        }
    )
    if created:
        print(f"Created Ward: {ward}")
    else:
        print(f"Ward {ward} already exists.")

    # Get an authority and a few citizens
    authority = User.objects.filter(role='AUTHORITY').first()
    if not authority:
        authority = User.objects.create_user(
            username='borivali_auth',
            password='password123',
            email='auth@borivali.gov',
            role='AUTHORITY',
            ward=ward
        )
    
    citizen = User.objects.filter(role='CITIZEN').first()
    if not citizen:
        citizen = User.objects.create_user(
            username='borivali_citizen',
            password='password123',
            email='citizen@borivali.in',
            role='CITIZEN',
            ward=ward
        )

    # Add Issues
    issues_data = [
        {
            'title': 'Severe Potholes on Link Road near IC Colony',
            'category': 'ROADS',
            'priority': 'HIGH',
            'description': 'Multiple deep potholes are causing traffic bottleneck and safety hazards for two-wheelers.',
            'address': 'Link Road, IC Colony, Borivali West',
            'latitude': 19.2450,
            'longitude': 72.8400,
        },
        {
            'title': 'Stagnant Water in SV Road Drainage',
            'category': 'DRAINAGE',
            'priority': 'MEDIUM',
            'description': 'Drainage system seems blocked near the station, causing foul smell and health risks.',
            'address': 'Station Road, Borivali West',
            'latitude': 19.2300,
            'longitude': 72.8570,
        },
        {
            'title': 'Street Lights Non-Functional at Gorai Creek Road',
            'category': 'STREET_LIGHTS',
            'priority': 'HIGH',
            'description': 'Entire stretch of Gorai Creek Road has no functional street lights for 1 week.',
            'address': 'Gorai Creek Rd, Borivali West',
            'latitude': 19.2380,
            'longitude': 72.8300,
        },
        {
            'title': 'Traffic Signal Sync Failure - Shimpoli',
            'category': 'ROADS',
            'priority': 'CRITICAL',
            'description': 'Major four-way signal at Shimpoli junction is perpetually stuck on red, causing mile-long tailbacks.',
            'address': 'Shimpoli Junction, Borivali West',
            'latitude': 19.2275,
            'longitude': 72.8440,
        },
        {
            'title': 'Unauthorized Dumping near Mangroves',
            'category': 'WASTE',
            'priority': 'HIGH',
            'description': 'Large trucks observed dumping construction debris into the sensitive mangrove zone.',
            'address': 'Gorai Mangroves Belt, Borivali West',
            'latitude': 19.2350,
            'longitude': 72.8250,
        },
        {
            'title': 'Main Water Pipe Burst - Ext 4',
            'category': 'WATER',
            'priority': 'CRITICAL',
            'description': 'High pressure burst flooding the commercial complex at Link Road junction.',
            'address': 'Link Road Commercial Sector, Borivali West',
            'latitude': 19.2410,
            'longitude': 72.8480,
        }
    ]

    for data in issues_data:
        issue, created = Issue.objects.get_or_create(
            title=data['title'],
            defaults={
                'description': data['description'],
                'category': data['category'],
                'priority': data['priority'],
                'latitude': data['latitude'],
                'longitude': data['longitude'],
                'address': data['address'],
                'ward': ward,
                'reported_by': citizen,
                'status': 'NEW'
            }
        )
        if created:
            print(f"Created Issue: {issue.title}")

    # Add Projects
    projects_data = [
        {
            'title': 'Borivali Station Skywalk Renovation',
            'category': 'INFRASTRUCTURE',
            'total_budget': 4500000,
            'spent_amount': 1200000,
            'description': 'Complete structural repair and aesthetic upgrade of the old skywalk connecting platform 1 to West.',
            'start_date': timezone.now().date() - timedelta(days=60),
            'expected_end_date': timezone.now().date() + timedelta(days=120),
            'progress_percentage': 25,
            'status': 'ONGOING'
        },
        {
            'title': 'New Gorai Public Park Development',
            'category': 'ENVIRONMENT',
            'total_budget': 8000000,
            'spent_amount': 0,
            'description': 'Converting abandoned plot near Gorai creek into a sustainable public park with jogging track.',
            'start_date': timezone.now().date() - timedelta(days=10),
            'expected_end_date': timezone.now().date() + timedelta(days=300),
            'progress_percentage': 5,
            'status': 'ONGOING'
        }
    ]

    for data in projects_data:
        project, created = Project.objects.get_or_create(
            title=data['title'],
            defaults={
                'description': data['description'],
                'category': data['category'],
                'total_budget': data['total_budget'],
                'spent_amount': data['spent_amount'],
                'start_date': data['start_date'],
                'expected_end_date': data['expected_end_date'],
                'progress_percentage': data['progress_percentage'],
                'status': data['status'],
                'ward': ward,
                'lead_authority': authority
            }
        )
        if created:
            print(f"Created Project: {project.title}")

    print("Borivali seeding complete!")

if __name__ == "__main__":
    seed_borivali()
