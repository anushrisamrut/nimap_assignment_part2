from django.urls import path
from . import views

urlpatterns = [
    # Client endpoints
    path('clients/', views.ClientListCreateView.as_view(), name='client-list-create'),
    path('clients/<int:pk>/', views.ClientDetailView.as_view(), name='client-detail'),
    
    # Project endpoints
    path('clients/<int:client_id>/projects/', views.ProjectCreateView.as_view(), name='project-create'),
    
    # User projects endpoint
    path('projects/', views.user_projects, name='user-projects'),
]
