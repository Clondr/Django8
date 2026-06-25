from django.shortcuts import render, redirect
from tasks import models
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import TaskForm
from django.urls import reverse_lazy
from .mixins import UserIsOwnerMixin, LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout as auth_logout
from django.contrib import messages
# Create your views here.

class TaskListView(ListView):
    # get_queryset - метод фільтрування задачі в залежності 
    # від того, які параметри були передані в GET запиті. 
    #get_context_data - метод повинен передавати додаткову форму фільтрації до контексту шаблону. 
    model = models.Task
    context_object_name = 'tasks'

    def get_queryset(self):
        queryset = super().get_queryset()
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['description'] = self.request.GET.get('description')
        return context

class TaskDetailView(DetailView):
    model = models.Task
    context_object_name = 'task'

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = models.Task
    form_class = TaskForm
    success_url = reverse_lazy('task-list')
    template_name = 'task_form.html'

    def form_valid(self, form):
        form.instance.creator = self.request.user
        return super().form_valid(form) 

class TaskUpdateView(LoginRequiredMixin, UserIsOwnerMixin, UpdateView):
    model = models.Task
    form_class = TaskForm
    success_url = reverse_lazy('task-list')
    template_name = 'task_form.html'

class TaskDeleteView(LoginRequiredMixin, UserIsOwnerMixin, DeleteView):
    model = models.Task
    success_url = reverse_lazy('task-list')
    template_name = 'task_confirm_delete.html'

@login_required
def logout(request):
    auth_logout(request)
    messages.info(request, 'Ви успішно вийшли з облікового запису.')
    return redirect('home')

def home(request):
    return render(request, 'tasks/home.html')