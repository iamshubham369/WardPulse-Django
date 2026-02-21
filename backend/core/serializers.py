from rest_framework import serializers
from .models import User, Ward

class WardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ward
        fields = ['id', 'name', 'number', 'center_lat', 'center_lng']

class UserSerializer(serializers.ModelSerializer):
    reported_issues_count = serializers.IntegerField(source='reported_issues.count', read_only=True)
    poll_votes_count = serializers.IntegerField(source='pollvote_set.count', read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'phone', 'ward', 'karma', 'level', 'badges', 'kyc_number', 'kyc_type', 'is_verified', 'reported_issues_count', 'poll_votes_count']
        read_only_fields = ['role', 'karma', 'level', 'badges', 'is_verified', 'reported_issues_count', 'poll_votes_count']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'email', 'role', 'phone', 'ward', 'kyc_number', 'kyc_type', 'is_verified']
        extra_kwargs = {
            'email': {'required': True},
            'phone': {'required': False},
            'ward': {'required': False},
            'kyc_number': {'required': False},
            'kyc_type': {'required': False},
            'is_verified': {'required': False},
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data.get('email', ''),
            role=validated_data.get('role', 'CITIZEN'),
            phone=validated_data.get('phone', ''),
            ward=validated_data.get('ward', None)
        )
        user.kyc_number = validated_data.get('kyc_number', '')
        user.kyc_type = validated_data.get('kyc_type', '')
        user.is_verified = validated_data.get('is_verified', False)
        user.save()
        return user
