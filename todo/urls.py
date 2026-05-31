from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),                            # home page
    path('add/', views.add_todo, name='add_todo'),                  # add todo
    path('delete/<int:todo_id>/', views.delete_todo, name='delete_todo'),      # delete todo
    path('complete/<int:todo_id>/', views.complete_todo, name='complete_todo'), # complete todo
]