from django.urls import path
from .views import TaskListView, TaskDetailView, TaskCreateView, TaskUpdateView, TaskDeleteView, CommentUpdateView, logout, home
from django.contrib.auth import views as auth_views
urlpatterns = [
    path('task-list/', TaskListView.as_view(), name='task-list'),
    path('<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path('task-create/', TaskCreateView.as_view(), name='task-create'),
    path('<int:pk>/update/', TaskUpdateView.as_view(), name='task-update'),
    path('<int:pk>/delete/', TaskDeleteView.as_view(), name='task-delete'),
    # views для аутентификации и деаутентификации пользователей
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', logout, name='logout'),

    path('', home, name='home'),
    path('<int:pk>/comment-update/', CommentUpdateView.as_view(), name='edit-comment'),
]
