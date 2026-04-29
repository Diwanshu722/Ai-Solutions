from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('', views.home, name='home'),
    path('services/', views.services_page, name='services'),
    path('projects/', views.projects_page, name='projects'),
    path('projects/<slug:slug>/', views.project_detail, name='project_detail'),
    path('articles/', views.articles_page, name='articles'),
    path('articles/<slug:slug>/', views.article_detail, name='article_detail'),
    path('events/', views.events_page, name='events'),
    path('feedback/', views.feedback_page, name='feedback'),
    path('contact/', views.contact_page, name='contact'),

    # Chatbot
    path('api/chatbot/', views.chatbot_proxy, name='chatbot'),

    # Admin Panel
    path('admin-panel/login/', views.admin_login, name='admin_login'),
    path('admin-panel/logout/', views.admin_logout, name='admin_logout'),
    path('admin-panel/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # Inquiries
    path('admin-panel/inquiries/', views.admin_inquiries, name='admin_inquiries'),
    path('admin-panel/inquiries/<int:pk>/', views.admin_inquiry_detail, name='admin_inquiry_detail'),
    path('admin-panel/inquiries/<int:pk>/delete/', views.admin_inquiry_delete, name='admin_inquiry_delete'),

    # Services CRUD
    path('admin-panel/services/', views.services_list, name='admin_services'),
    path('admin-panel/services/create/', views.service_create, name='service_create'),
    path('admin-panel/services/<int:pk>/edit/', views.service_edit, name='service_edit'),
    path('admin-panel/services/<int:pk>/delete/', views.service_delete, name='service_delete'),

    # Projects CRUD
    path('admin-panel/projects/', views.projects_list, name='admin_projects'),
    path('admin-panel/projects/create/', views.project_create, name='project_create'),
    path('admin-panel/projects/<int:pk>/edit/', views.project_edit, name='project_edit'),
    path('admin-panel/projects/<int:pk>/delete/', views.project_delete, name='project_delete'),

    # Articles CRUD
    path('admin-panel/articles/', views.articles_list, name='admin_articles'),
    path('admin-panel/articles/create/', views.article_create, name='article_create'),
    path('admin-panel/articles/<int:pk>/edit/', views.article_edit, name='article_edit'),
    path('admin-panel/articles/<int:pk>/delete/', views.article_delete, name='article_delete'),

    # Events CRUD
    path('admin-panel/events/', views.events_list, name='admin_events'),
    path('admin-panel/events/create/', views.event_create, name='event_create'),
    path('admin-panel/events/<int:pk>/edit/', views.event_edit, name='event_edit'),
    path('admin-panel/events/<int:pk>/delete/', views.event_delete, name='event_delete'),

    # Gallery CRUD
    path('admin-panel/gallery/', views.gallery_list, name='admin_gallery'),
    path('admin-panel/gallery/create/', views.gallery_create, name='gallery_create'),
    path('admin-panel/gallery/<int:pk>/edit/', views.gallery_edit, name='gallery_edit'),
    path('admin-panel/gallery/<int:pk>/delete/', views.gallery_delete, name='gallery_delete'),

    # Feedbacks CRUD
    path('admin-panel/feedbacks/', views.feedbacks_list, name='admin_feedbacks'),
    path('admin-panel/feedbacks/create/', views.feedback_create, name='feedback_create'),
    path('admin-panel/feedbacks/<int:pk>/edit/', views.feedback_edit, name='feedback_edit'),
    path('admin-panel/feedbacks/<int:pk>/delete/', views.feedback_delete, name='feedback_delete'),
]
