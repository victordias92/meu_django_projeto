from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages





def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            
            return redirect('home')
        print("erro")
        messages.error(request, "senha e usuariuo invalido")
        return render(request, 'login.html')
        
    return render(request, 'login.html')
    


@login_required   
def home_view(request): 
    return render(request, 'home.html',)








