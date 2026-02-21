from core.models import Ward, User
from django.contrib.auth import get_user_model

User = get_user_model()

def run():
    # Create Wards
    wards_data = [
        {'name': 'Central Ward', 'number': 1, 'lat': 12.9716, 'lng': 77.5946},
        {'name': 'North Ward', 'number': 2, 'lat': 13.0489, 'lng': 77.5933},
        {'name': 'East Ward', 'number': 3, 'lat': 12.9784, 'lng': 77.6408},
    ]
    
    for w in wards_data:
        Ward.objects.get_or_create(
            number=w['number'],
            defaults={'name': w['name'], 'center_lat': w['lat'], 'center_lng': w['lng']}
        )
    
    # Create Wards for users
    ward1 = Ward.objects.get(number=1)
    
    # Create sample issues with location data
    from issues.models import Issue
    # Ensure there are some issues
    if not Issue.objects.exists():
        Issue.objects.create(
            title='Pothole on Main St',
            description='Large pothole causing traffic delays.',
            category='ROADS',
            priority='HIGH',
            latitude=12.9718,
            longitude=77.5940,
            address='Main St, Ward 1',
            ward=ward1,
            status='NEW',
            reported_by=User.objects.get(username='citizen1')
        )
        Issue.objects.create(
            title='Broken streetlight',
            description='Streetlight not working near park.',
            category='STREET_LIGHTS',
            priority='MEDIUM',
            latitude=12.9725,
            longitude=77.5950,
            address='Park Ave, Ward 1',
            ward=ward1,
            status='NEW',
            reported_by=User.objects.get(username='citizen1')
        )
        Issue.objects.create(
            title='Stray Dog Menace',
            description='Large pack of stray dogs near school area.',
            category='OTHERS',
            priority='MEDIUM',
            latitude=12.9750,
            longitude=77.5920,
            address='School Lane, Ward 1',
            ward=ward1,
            status='NEW',
            reported_by=User.objects.get(username='citizen1')
        )
        Issue.objects.create(
            title='Illegal Garbage Dumping',
            description='Garbage being dumped on the roadside.',
            category='WASTE',
            priority='HIGH',
            latitude=12.9700,
            longitude=77.5960,
            address='Market Road, Ward 1',
            ward=ward1,
            status='PENDING',
            reported_by=User.objects.get(username='citizen1')
        )
        Issue.objects.create(
            title='Water Pipe Leakage',
            description='Main water line leaking for 2 days.',
            category='WATER',
            priority='HIGH',
            latitude=13.0495,
            longitude=77.5940,
            address='North Gate, Ward 2',
            ward=Ward.objects.get(number=2),
            status='IN_PROGRESS',
            reported_by=User.objects.get(username='citizen1')
        )
        Issue.objects.create(
            title='Open Drain Hazard',
            description='Drain cover missing on sidewalk.',
            category='DRAINAGE',
            priority='HIGH',
            latitude=12.9790,
            longitude=77.6410,
            address='East Plaza, Ward 3',
            ward=Ward.objects.get(number=3),
            status='NEW',
            reported_by=User.objects.get(username='citizen1')
        )
        Issue.objects.create(
            title='Dim Street Lights',
            description='Lights are too dim for safety at night.',
            category='STREET_LIGHTS',
            priority='LOW',
            latitude=12.9770,
            longitude=77.6420,
            address='Residential Block B, Ward 3',
            ward=Ward.objects.get(number=3),
            status='NEW',
            reported_by=User.objects.get(username='citizen1')
        )
        print('Sample issues created.')


    # Create Admin
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@wardpulse.com', 'admin123', role='ADMIN')
        print("Admin user created.")

    # Create Citizen
    if not User.objects.filter(username='citizen1').exists():
        User.objects.create_user('citizen1', 'citizen1@test.com', 'pass123', role='CITIZEN', ward=ward1)
        print("Citizen user created.")

    # Create Authority
    if not User.objects.filter(username='authority1').exists():
        User.objects.create_user('authority1', 'auth1@test.com', 'pass123', role='AUTHORITY', ward=ward1)
        print("Authority user created.")

    # Create Contractor
    if not User.objects.filter(username='contractor1').exists():
        User.objects.create_user('contractor1', 'cont1@test.com', 'pass123', role='CONTRACTOR', ward=ward1)
        print("Contractor user created.")
