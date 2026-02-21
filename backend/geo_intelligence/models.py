from django.db import models

# Ward and Issue models are now consolidated in 'core' and 'issues' apps.

class Infrastructure(models.Model):
    INFRA_TYPES = (
        ('ROAD', 'Road Network'),
        ('WATER', 'Water Line'),
        ('POWER', 'Power Grid'),
        ('WASTE', 'Waste Route'),
        ('LIGHT', 'Streetlight'),
    )
    
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=INFRA_TYPES)
    # Store geometry as GeoJSON in a JSONField
    geometry_data = models.JSONField(default=dict)
    condition_score = models.FloatField(default=100.0)
    last_maintenance_date = models.DateField(auto_now=True)

    def __str__(self):
        return f"{self.type}: {self.name}"
