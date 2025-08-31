from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Client, Project


class UserSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'name']

    def get_name(self, obj):
        return f"{obj.first_name} {obj.last_name}".strip() or obj.username


class ProjectSerializer(serializers.ModelSerializer):
    users = UserSerializer(many=True, read_only=True)
    client = serializers.StringRelatedField(read_only=True)
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Project
        fields = ['id', 'project_name', 'client', 'users', 'created_at', 'created_by']


class ProjectCreateSerializer(serializers.ModelSerializer):
    users = serializers.ListField(
        child=serializers.DictField(),
        write_only=True
    )

    class Meta:
        model = Project
        fields = ['project_name', 'users']

    def create(self, validated_data):
        users_data = validated_data.pop('users')
        client = self.context['client']
        created_by = self.context['request'].user
        
        project = Project.objects.create(
            project_name=validated_data['project_name'],
            client=client,
            created_by=created_by
        )
        
        # Assign users to the project
        for user_data in users_data:
            user_id = user_data.get('id')
            if user_id:
                try:
                    user = User.objects.get(id=user_id)
                    project.users.add(user)
                except User.DoesNotExist:
                    pass
        
        return project


class ClientSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    projects = ProjectSerializer(many=True, read_only=True)

    class Meta:
        model = Client
        fields = ['id', 'client_name', 'created_at', 'created_by', 'updated_at', 'projects']

    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


class ClientListSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Client
        fields = ['id', 'client_name', 'created_at', 'created_by']


class ClientDetailSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    projects = serializers.SerializerMethodField()

    class Meta:
        model = Client
        fields = ['id', 'client_name', 'created_at', 'created_by', 'updated_at', 'projects']

    def get_projects(self, obj):
        # Get projects assigned to the current user
        user = self.context['request'].user
        user_projects = obj.projects.filter(users=user)
        return ProjectSerializer(user_projects, many=True).data
