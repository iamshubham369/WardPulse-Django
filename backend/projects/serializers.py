from rest_framework import serializers
from .models import Project, ProjectUpdate, Invoice, ProjectUpvote, ProjectComment
from core.serializers import WardSerializer, UserSerializer

class ProjectUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectUpdate
        fields = '__all__'

class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = '__all__'

class ProjectCommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    replies = serializers.SerializerMethodField()

    class Meta:
        model = ProjectComment
        fields = ['id', 'user', 'text', 'parent', 'created_at', 'replies']

    def get_replies(self, obj):
        if obj.replies.exists():
            return ProjectCommentSerializer(obj.replies.all(), many=True).data
        return []

class ProjectSerializer(serializers.ModelSerializer):
    ward = WardSerializer(read_only=True)
    lead_authority = UserSerializer(read_only=True)
    updates = ProjectUpdateSerializer(many=True, read_only=True)
    invoices = InvoiceSerializer(many=True, read_only=True)
    upvotes_count = serializers.IntegerField(source='upvotes.count', read_only=True)
    has_upvoted = serializers.SerializerMethodField()
    comments = ProjectCommentSerializer(many=True, read_only=True)
    is_overdue = serializers.ReadOnlyField()
    predicted_end_date = serializers.ReadOnlyField()
    delay_days = serializers.ReadOnlyField()

    class Meta:
        model = Project
        fields = [
            'id', 'title', 'description', 'category', 'total_budget', 'spent_amount',
            'start_date', 'expected_end_date', 'actual_end_date', 'progress_percentage',
            'status', 'ward', 'lead_authority', 'created_at', 'updated_at',
            'updates', 'invoices', 'upvotes_count', 'has_upvoted', 'comments',
            'is_overdue', 'predicted_end_date', 'delay_days'
        ]

    def get_has_upvoted(self, obj):
        user = self.context.get('request').user
        if user and user.is_authenticated:
            return obj.upvotes.filter(user=user).exists()
        return False
