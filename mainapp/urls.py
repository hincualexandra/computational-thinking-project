from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_counties, name='main_page'),
    path('all_counties/', views.all_counties, name='all_counties'),
    path('bihor/', views.bihor, name='bihor'),
    path('test/',views.test, name='test'),
    path('county_details/<int:id>', views.details, name='county_details'),
    path('all_universities/', views.all_universities, name='all_universities'),
    path('university_details/<int:id>', views.university_details, name='university_details'),
    path('find-university/', views.find_university, name='find_university'),
    ]