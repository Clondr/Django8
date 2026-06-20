from django.shortcuts import render
from tasks import models
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import TaskForm
from django.urls import reverse_lazy
from .mixins import UserIsOwnerMixin
# Create your views here.

class TaskListView(ListView):
    model = models.Task
    context_object_name = 'tasks'

class TaskDetailView(DetailView):
    model = models.Task
    context_object_name = 'task'

class TaskCreateView(CreateView):
    model = models.Task
    form_class = TaskForm
    success_url = reverse_lazy('task-list')
    template_name = 'task_form.html'

    def form_valid(self, form):
        form.instance.creator = self.request.user
        return super().form_valid(form)

class TaskUpdateView(UserIsOwnerMixin, UpdateView):
    model = models.Task
    form_class = TaskForm
    success_url = reverse_lazy('task-list')
    template_name = 'task_form.html'

class TaskDeleteView(UserIsOwnerMixin, DeleteView):
    model = models.Task
    success_url = reverse_lazy('task-list')
    template_name = 'task_confirm_delete.html'
