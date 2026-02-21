from rest_framework import serializers
from .models import Issue, IssueImage, Upvote, Comment, Rating
from core.serializers import UserSerializer, WardSerializer

class IssueImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = IssueImage
        fields = ['id', 'image', 'uploaded_at']

class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ['id', 'user', 'text', 'parent', 'created_at', 'replies']

    def get_replies(self, obj):
        if obj.replies.exists():
            return CommentSerializer(obj.replies.all(), many=True).data
        return []

class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = ['id', 'score', 'feedback', 'created_at']

class IssueSerializer(serializers.ModelSerializer):
    reported_by = UserSerializer(read_only=True)
    assigned_authority = UserSerializer(read_only=True)
    assigned_contractor = UserSerializer(read_only=True)
    ward = WardSerializer(read_only=True)
    images = IssueImageSerializer(many=True, read_only=True)
    upvotes_count = serializers.IntegerField(source='upvotes.count', read_only=True)
    has_upvoted = serializers.SerializerMethodField()
    rating = RatingSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Issue
        fields = [
            'id', 'title', 'description', 'category', 'latitude', 'longitude', 
            'address', 'ward', 'status', 'reported_by', 'assigned_authority', 
            'assigned_contractor', 'created_at', 'updated_at', 'completed_at',
            'images', 'upvotes_count', 'has_upvoted', 'rating', 'comments', 'impact_score'
        ]

    def get_has_upvoted(self, obj):
        user = self.context.get('request').user
        if user.is_authenticated:
            return obj.upvotes.filter(user=user).exists()
        return False
