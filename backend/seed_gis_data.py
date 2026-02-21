import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from geo_intelligence.models import Ward, SpatialIssue, Infrastructure

def seed_gis_data():
    # 1. Create a Sample Ward (Boundary as JSON)
    ward_boundary = {
        "type": "MultiPolygon",
        "coordinates": [[[
            [77.58, 12.96], [77.60, 12.96], [77.60, 12.98], [77.58, 12.98], [77.58, 12.96]
        ]]]
    }
    
    Ward.objects.update_or_create(
        ward_code='W-01',
        defaults={
            'name': 'Central Intelligence Ward',
            'boundary_data': ward_boundary,
            'population': 45000,
            'sustainability_score': 82.5
        }
    )
    print("Seeded GIS Ward")

    # 2. Create Spatial Issues (Lat/Lng points)
    issues = [
        {'title': 'Road Cavity', 'cat': 'ROADS', 'sev': 5, 'pos': (77.59, 12.97)},
        {'title': 'Water Leakage', 'cat': 'WATER', 'sev': 3, 'pos': (77.585, 12.975)},
        {'title': 'Broken Lamp', 'cat': 'LIGHTS', 'sev': 2, 'pos': (77.595, 12.965)},
        {'title': 'Garbage Pile', 'cat': 'WASTE', 'sev': 4, 'pos': (77.588, 12.968)},
    ]
    
    for i in issues:
        SpatialIssue.objects.get_or_create(
            title=i['title'],
            category=i['cat'],
            defaults={
                'severity': i['sev'],
                'lat': i['pos'][1],
                'lng': i['pos'][0]
            }
        )
    print(f"Seeded {len(issues)} Spatial Issues")

    # 3. Create Infrastructure (Geometry as JSON)
    infra_geom = {
        "type": "LineString",
        "coordinates": [[77.58, 12.97], [77.60, 12.97]]
    }
    Infrastructure.objects.update_or_create(
        name='Main Arterial Pipeline',
        defaults={
            'type': 'WATER',
            'geometry_data': infra_geom,
            'condition_score': 78.0
        }
    )
    print("Seeded GIS Infrastructure")

if __name__ == '__main__':
    seed_gis_data()
