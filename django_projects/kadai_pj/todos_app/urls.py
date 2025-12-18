from django.urls import path
from . import views

urlpatterns = [
    path('', views.todo_list, name='todo_list'),
    path('todos/detail/<int:todo_id>/', views.todo_detail, name='todo_detail'),
    path('todos/create/', views.todo_create, name='todo_create'),
    path('todos/edit/<int:todo_id>/', views.todo_edit, name='todo_edit'),
    path('todos/delete/<int:todo_id>/', views.todo_delete, name='todo_delete'),
    path('todos/toggle/<int:todo_id>/', views.todo_toggle, name='todo_toggle'),
]