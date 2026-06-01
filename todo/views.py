from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
import random
from .models import Task
from .forms import TaskForm

def index(request):
    tasks = Task.objects.filter(completed=False)
    completed_tasks = Task.objects.filter(completed=True)
    form = TaskForm()
    messages = [
        "امروز یه روز عالی برای انجام کاره! 💪",
        "با هر تسک کامل شده، یه قدم به هدفت نزدیک‌تر شو! 🚀",
        "یادت نره، حتی کارهای کوچیک هم مهمن! ✨",
        "یه نفس عمیق بکش و شروع کن! 🧘",
    ]
    message = random.choice(messages)
    now = timezone.now()
    return render(request, 'index.html', {
        'tasks': tasks,
        'completed_tasks': completed_tasks,
        'form': form,
        'message': message,
        'now': now
    })

def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_at = timezone.now()
            task.save()
            return redirect('index')
    return redirect('index')
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = True
    task.save()
    return redirect('index')

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect('index')