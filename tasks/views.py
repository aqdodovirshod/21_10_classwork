from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.models import User
from django.http import HttpResponse

def get_all_tasks(request):
    if request.method == "GET":
        tasks = Task.objects.all()
        return render(request, "home.html", context={"data": tasks})
    
def add_task(request):
    if request.method =="GET":
        users = User.objects.all()
        return render(request, "create.html", context = {"users": users})
    elif request.method == "POST":
        title = request.POST.get("title", None)
        description = request.POST.get("description", None)
        due_date = request.POST.get("due_date", None)
        user_id = request.POST.get("user_id", None)
        status = request.POST.get("status")
        if not title or not description or not due_date or not user_id or not status:
            return HttpResponse("Fields are required")
        user = User.objects.filter(id=user_id).first()
        if not user:
            return HttpResponse(f"User with id {user_id} not found")
        Task.objects.create(title=title, description=description, due_date=due_date, user=user, status=status)
        return redirect("get-tasks")


def get_task_by_id(request, pk):
    if request.method == "GET":
        task = Task.objects.filter(id=pk).first()
        if not task:
            return HttpResponse("Task not found")
        return render(request, "task_detail.html", context={"task": task})
    

def task_update_view(request, pk):
    task = Task.objects.filter(id=pk).first()
    if not task:
        return HttpResponse("Task not found")
    if request.method == "GET":
        users = User.objects.all()
        return render(request, "create.html", context={"users": users, "task": task})
    elif request.method == "POST":
        title = request.POST.get("title", task.title)
        description = request.POST.get("description", task.description)
        due_date = request.POST.get("due_date", task.due_date)
        user_id = request.POST.get("user_id", task.user.id)
        status = request.POST.get("status", task.status)
        user = User.objects.filter(id=user_id).first()
        if not user:
            return HttpResponse(f"User with id {user_id} not found")
        task.title = title
        task.description = description
        task.due_date = due_date
        task.user = user
        task.status = status
        task.save()
        return redirect("task-detail", pk=task.id)
    

def task_delete_view(request, pk):
    task = Task.objects.filter(id=pk).first()
    if not task:
            return HttpResponse(f"Task with id {pk} not found")
    if request.method == "GET":
        return render(request, "confirm-delete.html", context={"task":task})
    elif request.method == "POST":
        task.delete()
        return redirect("get-tasks")


