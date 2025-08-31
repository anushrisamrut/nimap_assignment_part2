from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Client, Project
from .serializers import (
    ClientListSerializer, 
    ClientDetailSerializer, 
    ClientSerializer,
    ProjectCreateSerializer,
    ProjectSerializer
)


class ClientListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return ClientListSerializer
        return ClientSerializer
    
    def get_queryset(self):
        return Client.objects.all()


class ClientDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Client.objects.all()
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return ClientDetailSerializer
        return ClientSerializer
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


class ProjectCreateView(generics.CreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProjectCreateSerializer
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        client_id = self.kwargs.get('client_id')
        context['client'] = Client.objects.get(id=client_id)
        return context


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_projects(request):
    """
    Retrieve all projects assigned to the logged-in user
    """
    user = request.user
    projects = Project.objects.filter(users=user)
    serializer = ProjectSerializer(projects, many=True)
    return Response(serializer.data)