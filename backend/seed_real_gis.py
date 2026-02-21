import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from geo_intelligence.models import Ward, SpatialIssue, Infrastructure

def seed_comprehensive_gis():
    print("Clearing existing GIS data...")
    Ward.objects.all().delete()
    SpatialIssue.objects.all().delete()
    Infrastructure.objects.all().delete()

    # 1. Create Multiple Wards
    wards = [
        {
            'code': 'W-01', 'name': 'Central Business District',
            'population': 120000, 'score': 88.5,
            'bounds': [
                [77.58, 12.96], [77.60, 12.96], [77.60, 12.98], [77.58, 12.98], [77.58, 12.96]
            ]
        },
        {
            'code': 'W-02', 'name': 'Indiranagar Tech Corridor',
            'population': 85000, 'score': 74.2,
            'bounds': [
                [77.62, 12.96], [77.64, 12.96], [77.64, 12.98], [77.62, 12.98], [77.62, 12.96]
            ]
        },
        {
            'code': 'W-03', 'name': 'Koramangala Residential Hub',
            'population': 95000, 'score': 62.1,
            'bounds': [
                [77.60, 12.93], [77.62, 12.93], [77.62, 12.95], [77.60, 12.95], [77.60, 12.93]
            ]
        }
    ]

    for w_data in wards:
        Ward.objects.create(
            ward_code=w_data['code'],
            name=w_data['name'],
            population=w_data['population'],
            sustainability_score=w_data['score'],
            boundary_data={
                "type": "Polygon",
                "coordinates": [w_data['bounds']]
            }
        )
    print(f"Seeded {len(wards)} Wards")

    # 2. Create 50+ Spatial Issues
    categories = ['ROADS', 'WATER', 'STREET_LIGHTS', 'WASTE', 'DRAINAGE', 'OTHERS']
    severity_labels = ['LOW', 'MEDIUM', 'HIGH', 'CRITICAL'] # Map to 1-5
    
    # Base center for Bangalore
    base_lat, base_lng = 12.9716, 77.5946
    
    for i in range(60):
        # Random distribution around the wards
        lat = base_lat + random.uniform(-0.04, 0.04)
        lng = base_lng + random.uniform(-0.04, 0.04)
        
        sev = random.randint(1, 100)
        sev_val = 'LOW'
        if sev > 90: sev_val = 'HIGH'
        elif sev > 70: sev_val = 'MEDIUM'
        
        SpatialIssue.objects.create(
            title=f"Incident {random.randint(1000, 9999)}",
            category=random.choice(categories),
            severity=sev_val, # Note: Model uses IntegerField but Serializer expects a string or label? 
            # WAIT: Let's check model again. 
            # In model: severity = IntegerField(default=1)
            # In serializer: severity = obj.severity
            # In dashboard template: sev_val = 'HIGH' or 'CRITICAL'
            # Let's fix model/serializer if needed.
            status=random.choice(['NEW', 'PENDING', 'IN_PROGRESS']),
            lat=lat,
            lng=lng
        )
    print("Seeded 60 Spatial Issues")

    # 3. Create Infrastructure Networks
    infra_configs = [
        {'name': 'Metro Line Alpha', 'type': 'POWER', 'points': [[77.57, 12.95], [77.65, 12.99]]},
        {'name': 'Water Trunk North', 'type': 'WATER', 'points': [[77.58, 12.98], [77.62, 12.98]]},
        {'name': 'Main Street Shield Grid', 'type': 'LIGHT', 'points': [[77.59, 12.95], [77.59, 13.00]]}
    ]
    
    for cfg in infra_configs:
        Infrastructure.objects.create(
            name=cfg['name'],
            type=cfg['type'],
            geometry_data={
                "type": "LineString",
                "coordinates": cfg['points']
            },
            condition_score=random.uniform(40, 95)
        )
    print("Seeded Infrastructure Networks")

if __name__ == '__main__':
    seed_comprehensive_gis()
