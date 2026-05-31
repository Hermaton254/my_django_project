from django.shortcuts import render, redirect
from .models import Todo

# Show all todos
def index(request):
    todos = Todo.objects.all()  # get all todos from database
    return render(request, 'todo/index.html', {'todos': todos})

# Add a new todo
def add_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')  # get text from form
        Todo.objects.create(title=title)   # save to database
    return redirect('index')               # go back to home page

# Delete a todo
def delete_todo(request, todo_id):
    todo = Todo.objects.get(id=todo_id)  # find the todo
    todo.delete()                         # delete it
    return redirect('index')              # go back to home page

# Mark todo as completed
def complete_todo(request, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.completed = True
    todo.save()
    return redirect('index')
