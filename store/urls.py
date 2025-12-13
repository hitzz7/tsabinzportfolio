from . import views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
app_name = 'store'

urlpatterns = [
    path('',views.home, name="home"),
    
    path("projects/", views.project_list, name="project_list"),
    

    path("videos/", views.video_list, name="video_list"),
     path('services/', views.services, name='services'),
       path('about/', views.about, name='about'),
       path('work/', views.project_list, name='work'),
         
        #  path('start /', views.start, name='start'),
         path('contact/', views.contact, name='contact'),
    path('success/', views.success, name='success'),
    path('project_showcase/', views.project_showcase, name='project_showcase'),
    path("category/<int:category_id>/", views.category_projects, name="category_projects"),
    
]

