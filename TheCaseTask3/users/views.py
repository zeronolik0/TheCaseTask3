from django.shortcuts import render, redirect
from django.contrib import messages
from .models import UserName
from .forms import UserNameForm

def index(request):
    recent_users = UserName.objects.all()[:5]
    
    if request.method == 'POST':
        form = UserNameForm(request.POST)
        if form.is_valid():
            user_name = form.save()
            messages.success(request, f'Привет, {user_name.name}!')
            return redirect('users:index') 
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = UserNameForm()
    
    last_user = UserName.objects.last()
    
    context = {
        'form': form,
        'recent_users': recent_users,
        'last_user': last_user,
        'total_users': UserName.objects.count(),
    }
    return render(request, 'users/index.html', context)