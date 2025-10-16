from django.shortcuts import render,redirect
from .forms import RegisterForm
from django.contrib.auth import login
# Create your views here.
def Register(request):
    #Formulaire
    form=RegisterForm()
    if request.method=="POST":
        form=RegisterForm(request.POST)
        if form.is_valid():
            utilisateur=form.save()
            #1er choix:Redirection vers login
            # return redirect('Login')
            #2ème choix: login ensuite redirection vers Acceuil / Hello
            login(request,user=utilisateur)
            return redirect('hello')
    return render(request,'registration/register.html',{'ff':form})