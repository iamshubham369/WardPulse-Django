from django.contrib import admin
from .models import Issue, IssueImage, Upvote, Comment, Rating

@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'ward', 'priority', 'reported_by', 'created_at')
    list_filter = ('status', 'category', 'priority', 'ward')
    search_fields = ('title', 'description', 'address')
    readonly_fields = ('created_at', 'updated_at', 'completed_at')

admin.site.register(IssueImage)
admin.site.register(Upvote)
admin.site.register(Comment)
admin.site.register(Rating)
