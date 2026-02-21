import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from campaigns.models import Campaign

def upgrade():
    print("Upgrading campaigns to Zenith standards...")
    
    data = [
        {
            'title': 'Eco Ward 360',
            'subtitle': 'Algorithmic recycling tracking and reward systems.',
            'category': 'GREEN',
            'description': 'A data-driven approach to waste management. Track collection efficiency in real-time.',
            'full_detail': 'Eco Ward 360 leverages AI to optimize waste collection routes and incentivize community recycling through a verified reward system.',
            'three_js_config': {'type': 'city_block', 'color': '#10b981', 'rotation': 0.005}
        },
        {
            'title': 'Radiant Grid',
            'subtitle': 'Community-led smart energy grid visualization.',
            'category': 'HEALTH', # Using Health as a fallback if energy isn't there, or CLEAN
            'description': 'Implementing community-led solar grids for shared energy independence.',
            'full_detail': 'Radiant Grid visualizes local solar production and enables peer-to-peer energy sharing within the ward ecosystem.',
            'three_js_config': {'type': 'solar_panel', 'color': '#f59e0b', 'rotation': 0.008}
        },
        {
            'title': 'Street Shield',
            'subtitle': 'Predictive incident mapping for urban walkways.',
            'category': 'SAFETY',
            'description': 'Real-time incident mapping and preventive maintenance for street infrastructure.',
            'full_detail': 'Street Shield uses predictive analytics to identify safety hotspots and automate maintenance requests for street lighting and security.',
            'three_js_config': {'type': 'glowing_path', 'color': '#6366f1', 'rotation': 0.01}
        }
    ]

    for item in data:
        campaign, created = Campaign.objects.update_or_create(
            title=item['title'],
            defaults={
                'subtitle': item['subtitle'],
                'category': item['category'],
                'slug': item['title'].lower().replace(' ', '-'),
                'description': item['description'],
                'full_detail': item['full_detail'],
                'three_js_config': item['three_js_config']
            }
        )
        print(f"Updated: {campaign.title}")

if __name__ == "__main__":
    upgrade()
