from django.db import models

class Campaign(models.Model):
    CATEGORY_CHOICES = (
        ('GREEN', 'Green Initiative'),
        ('CLEAN', 'Clean City'),
        ('SAFETY', 'Safety First'),
        ('HEALTH', 'Public Health'),
        ('EDUCATION', 'Civic Education'),
    )
    
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=500, blank=True)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='CLEAN')
    description = models.TextField()
    full_detail = models.TextField() # Extended detail for detail page
    
    # 3D Context Metadata
    # stores parameters for Three.js (e.g., {'type': 'rotating_globe', 'pulse_color': '#0ea5e9'})
    three_js_config = models.JSONField(default=dict, blank=True)
    
    image_fallback = models.ImageField(upload_to='campaigns/', blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
