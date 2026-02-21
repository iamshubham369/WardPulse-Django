import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wardpulse_backend.settings')
django.setup()

from campaigns.models import Campaign

def seed_campaigns():
    campaigns = [
        {
            'title': 'Eco Ward 360',
            'subtitle': 'Transforming our community through algorithmic recycling.',
            'slug': 'eco-ward-360',
            'category': 'CLEAN',
            'description': 'A data-driven approach to waste management. Track collection efficiency in real-time.',
            'full_detail': 'Our Eco Ward 360 initiative leverages machine learning to predict overflow in smart bins across the ward. By participating, citizens can earn Karma points for every verified recycling action. Total ward waste reduction target: 40% by Q4.',
            'three_js_config': {'type': 'city_block', 'color': '#10b981', 'rotation': 0.005}
        },
        {
            'title': 'Radiant Grid',
            'subtitle': 'Powering our ward with the sustainable energy of tomorrow.',
            'slug': 'radiant-grid',
            'category': 'GREEN',
            'description': 'Implementing community-led solar grids for shared energy independence.',
            'full_detail': 'Radiant Grid aims to install 500+ integrated solar panels across public buildings and residential clusters. The platform visualizes energy disbursement through a real-time smart grid overview. Every unit generated reduces the ward carbon footprint.',
            'three_js_config': {'type': 'solar_panel', 'color': '#f59e0b', 'rotation': 0.008}
        },
        {
            'title': 'Street Shield',
            'subtitle': 'Intelligent lighting and incident-free urban walkways.',
            'slug': 'street-shield',
            'category': 'SAFETY',
            'description': 'Real-time incident mapping and preventive maintenance for street infrastructure.',
            'full_detail': 'The Street Shield uses IoT-enabled lighting that adjusts brightness based on urban activity level. Citizens can report dark zones immediately via the WardPulse app, triggering rapid response contractor tickets. Priority: High-traffic pedestrian corridors.',
            'three_js_config': {'type': 'glowing_path', 'color': '#6366f1', 'rotation': 0.01}
        }
    ]

    for c in campaigns:
        Campaign.objects.update_or_create(slug=c['slug'], defaults=c)
        print(f"Seeded campaign: {c['title']}")

if __name__ == '__main__':
    seed_campaigns()
