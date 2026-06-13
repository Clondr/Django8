from django.shortcuts import render
from tasks import models
from django.views.generic import ListView

# Create your views here.

class TaskListView(ListView):
    model = models.Task
    template_name = 'task_list.html'
    context_object_name = 'tasks'