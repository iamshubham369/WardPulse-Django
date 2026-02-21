from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

class Project(models.Model):
    STATUS_CHOICES = (
        ('PLANNED', 'Planned'),
        ('ONGOING', 'Ongoing'),
        ('ON_HOLD', 'On Hold'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    )
    CATEGORY_CHOICES = (
        ('INFRASTRUCTURE', 'Infrastructure'),
        ('UTILITIES', 'Utilities'),
        ('HEALTHCARE', 'Healthcare'),
        ('EDUCATION', 'Education'),
        ('ENVIRONMENT', 'Environment'),
        ('OTHERS', 'Others'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    
    total_budget = models.DecimalField(max_digits=15, decimal_places=2)
    spent_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    start_date = models.DateField()
    expected_end_date = models.DateField()
    actual_end_date = models.DateField(null=True, blank=True)
    
    progress_percentage = models.IntegerField(default=0) # 0-100
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PLANNED')
    
    ward = models.ForeignKey('core.Ward', on_delete=models.CASCADE, related_name='projects')
    lead_authority = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_projects')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    @property
    def is_overdue(self):
        if self.status != 'COMPLETED' and self.expected_end_date < timezone.now().date():
            return True
        return False

    @property
    def predicted_end_date(self):
        if self.status == 'COMPLETED':
            return self.actual_end_date
        
        if self.progress_percentage == 0:
            return self.expected_end_date

        days_elapsed = (timezone.now().date() - self.start_date).days
        if days_elapsed <= 0:
            return self.expected_end_date
            
        rate = self.progress_percentage / days_elapsed # progress per day
        if rate == 0:
            return self.expected_end_date
            
        days_remaining = (100 - self.progress_percentage) / rate
        return self.start_date + timedelta(days=int(days_elapsed + days_remaining))

    @property
    def delay_days(self):
        prediction = self.predicted_end_date
        if not prediction:
            return 0
        delay = (prediction - self.expected_end_date).days
        return max(0, delay)

class ProjectUpdate(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='updates')
    update_text = models.TextField()
    progress_percentage = models.IntegerField()
    image = models.ImageField(upload_to='projects/updates/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Update for {self.project.title} at {self.progress_percentage}%"

class Invoice(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('PAID', 'Paid'),
        ('REJECTED', 'Rejected'),
    )
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='invoices')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField()
    vendor_name = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    invoice_file = models.FileField(upload_to='projects/invoices/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice for {self.project.title} - {self.amount}"

class ProjectUpvote(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='upvotes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('project', 'user')

class ProjectComment(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.user.username} on {self.project.title}"
