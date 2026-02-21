import os
import django
import random
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from projects.models import Project, ProjectUpdate, Invoice
from core.models import Ward, User

def seed_projects():
    # Ensure we have wards and authorities
    wards = Ward.objects.all()
    if not wards:
        print("No wards found. Run seed.py first.")
        return
    
    authorities = User.objects.filter(role='AUTHORITY')
    if not authorities:
        print("No authorities found. Run seed.py first.")
        return

    # Sample Projects
    sample_data = [
        {
            'title': 'Ward 5 Stormwater Drainage Overhaul',
            'description': 'Comprehensive reconstruction of the primary drainage system in Ward 5 to prevent seasonal flooding and improve sanitation.',
            'category': 'INFRASTRUCTURE',
            'total_budget': 15000000.00,
            'spent_amount': 4500000.00,
            'start_date': datetime.now() - timedelta(days=90),
            'expected_end_date': datetime.now() + timedelta(days=120),
            'progress_percentage': 35,
            'status': 'ONGOING'
        },
        {
            'title': 'Smart Street Lighting Initiative',
            'description': 'Installation of 500+ IoT-enabled LED street lights across the main arterial roads of the ward for better safety and energy efficiency.',
            'category': 'UTILITIES',
            'total_budget': 850000.00,
            'spent_amount': 850000.00,
            'start_date': datetime.now() - timedelta(days=180),
            'expected_end_date': datetime.now() - timedelta(days=10),
            'actual_end_date': datetime.now() - timedelta(days=5),
            'progress_percentage': 100,
            'status': 'COMPLETED'
        },
        {
            'title': 'Community Health Center Renovation',
            'description': 'Upgrading the primary health center with modern diagnostic equipment and expanded patient wait areas.',
            'category': 'HEALTHCARE',
            'total_budget': 4500000.00,
            'spent_amount': 1200000.00,
            'start_date': datetime.now() - timedelta(days=30),
            'expected_end_date': datetime.now() + timedelta(days=200),
            'progress_percentage': 15,
            'status': 'ONGOING'
        }
    ]

    for data in sample_data:
        project, created = Project.objects.get_or_create(
            title=data['title'],
            defaults={
                'description': data['description'],
                'category': data['category'],
                'total_budget': data['total_budget'],
                'spent_amount': data['spent_amount'],
                'start_date': data['start_date'],
                'expected_end_date': data['expected_end_date'],
                'actual_end_date': data.get('actual_end_date'),
                'progress_percentage': data['progress_percentage'],
                'status': data['status'],
                'ward': random.choice(wards),
                'lead_authority': random.choice(authorities)
            }
        )
        if created:
            print(f"Created project: {project.title}")
            
            # Add some updates
            ProjectUpdate.objects.create(
                project=project,
                update_text=f"Initial survey and procurement completed for {project.title}.",
                progress_percentage=10
            )
            
            if project.progress_percentage > 20:
                ProjectUpdate.objects.create(
                    project=project,
                    update_text="Foundation work and primary structure implementation in progress.",
                    progress_percentage=25
                )

            # Add some invoices
            Invoice.objects.create(
                project=project,
                amount=data['spent_amount'] * 0.4,
                description="Initial consultancy and site survey fees.",
                vendor_name="Civic Design Group",
                status='PAID'
            )
            Invoice.objects.create(
                project=project,
                amount=data['spent_amount'] * 0.6,
                description="Procurement of raw materials (Steel, Concrete).",
                vendor_name="National Infrastructure Corp",
                status='PAID'
            )

if __name__ == "__main__":
    seed_projects()
