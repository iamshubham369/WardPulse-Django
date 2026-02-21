from django.db import models
from django.conf import settings

class Issue(models.Model):
    STATUS_CHOICES = (
        ('NEW', 'New'),
        ('PENDING', 'Pending'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
    )
    CATEGORY_CHOICES = (
        ('ROADS', 'Roads & Potholes'),
        ('WATER', 'Water Supply'),
        ('STREET_LIGHTS', 'Street Lights'),
        ('WASTE', 'Waste Management'),
        ('DRAINAGE', 'Drainage'),
        ('OTHERS', 'Others'),
    )

    PRIORITY_CHOICES = (
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='MEDIUM')
    latitude = models.FloatField()
    longitude = models.FloatField()
    address = models.TextField()
    ward = models.ForeignKey('core.Ward', on_delete=models.CASCADE, related_name='issues')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='NEW')
    
    reported_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reported_issues')
    assigned_authority = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_issues')
    assigned_contractor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='jobs')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    @property
    def impact_score(self):
        priority_weights = {'HIGH': 20, 'MEDIUM': 10, 'LOW': 5}
        base_score = priority_weights.get(self.priority, 0)
        # We need to handle counts carefully
        try:
            upvotes = self.upvotes.count()
            comments = self.comments.count()
        except:
            upvotes = 0
            comments = 0
        return base_score + (upvotes * 2) + comments

    def __str__(self):
        return self.title

class IssueImage(models.Model):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='issues/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

class Upvote(models.Model):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='upvotes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('issue', 'user')

class Comment(models.Model):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)

class Rating(models.Model):
    issue = models.OneToOneField(Issue, on_delete=models.CASCADE, related_name='rating')
    score = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Poll(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    ward = models.ForeignKey('core.Ward', on_delete=models.CASCADE, related_name='polls')
    creator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    def __str__(self):
        return self.title

class PollOption(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='options')
    text = models.CharField(max_length=255)

class PollVote(models.Model):
    option = models.ForeignKey(PollOption, on_delete=models.CASCADE, related_name='voters')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('option', 'user')
