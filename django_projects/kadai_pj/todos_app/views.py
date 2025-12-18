from django.shortcuts import render, redirect, get_object_or_404
from .forms import TodoForm
from .models import Todo
# import requests


def todo_list(request):
    all_todos = Todo.objects.all().order_by('-created_at') #DBからレコードの取得を行う処理
    todos = all_todos.filter(is_completed=False)
    todos_comp = all_todos.filter(is_completed=True)
    context = {
                'todos': todos,
                'todos_comp': todos_comp,
            }
    return render(request, 'todos/todo_list.html', context)


def todo_detail(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    return render(request, 'todos/todo_detail.html', {'todo': todo})

def todo_toggle(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        print('POST')
        todo.is_completed = not todo.is_completed
        todo.save()
        print(todo.is_completed)
        return redirect('todo_list')
        # form = TodoForm(request.POST, instance=todo)
        # if form.is_valid():
        #     form.save()
        #     return redirect('todo_list')
    else:
        form = TodoForm(instance=todo)
    return redirect('todo_list')

#新規登録のメソッド
def todo_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            todo = form.save()
            return redirect('todo_detail', todo_id=todo.id)
    else:
        form = TodoForm()
    return render(request, 'todos/todo_form.html', {'form': form, 'title': '新規作成'})
#編集のメソッド
def todo_edit(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        form = TodoForm(request.POST, instance=todo)
        if form.is_valid():
            form.save()
            return redirect('todo_detail', todo_id=todo.id)
    else:
        form = TodoForm(instance=todo)
    return render(request, 'todos/todo_form.html', {'form': form, 'title': 'TODO編集'})

def todo_delete(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    if request.method == 'POST':
        todo.delete()
        return redirect('todo_list')
    return render(request, 'todos/todo_confirm_delete.html', {'todo': todo})