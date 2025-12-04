from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add_students/', views.add_students, name='add_students'),
    path('view_student_list/', views.view_student_list, name='view_student_list'),
    path('update/<int:student_id>/', views.update, name='update'),
    path('delete/<int:student_id>/', views.delete, name='delete'),
]

