from django.urls import path
from . views import *
urlpatterns = [
    path('', get_all_tasks, name = "get-tasks"),
    path('add/', add_task, name='add-task'),
    path('<int:pk>', get_task_by_id, name = "task-detail"),
    path('edit/<int:pk>', task_update_view, name="task-update"),
    path('delete/<int:pk>', task_delete_view, name="task-delete"),
]