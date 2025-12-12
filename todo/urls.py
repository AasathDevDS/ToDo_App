from django.urls import path,include
from . import views

urlpatterns = [
  #mark as done  
  path("mark_as_done/<int:pk>", views.mark_as_done, name = 'mark_as_done'),
  #mark as undone 
  path("mark_as_undone/<int:pk>", views.mark_as_undone, name = 'mark_as_undone'),
  #delete task
  path("delete/<int:pk>",views.delete, name = 'delete'),
  # Add Task
  path('addtask/', views.addtask, name = 'addtask'),
  #Edit Task
  path('edit_task/<int:pk>',views.edit_task, name = 'edit_task'),
  #Search
  path('search/', views.search, name = 'search'),

]