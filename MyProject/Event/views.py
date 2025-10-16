from django.shortcuts import render,redirect
from django.views.generic import ListView,CreateView,UpdateView,DetailView,DeleteView
from .models import Event,participation_event
from .forms import EventForm
from Person.models import Person
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
# Create your views here.
@login_required(login_url="Login")
def listEvent(request):
    list=Event.objects.all()#select * from Event
    return render(request,'Event/list.html',{'ll':list})
def list_filtered(request):
    list=Event.objects.filter(state=False).order_by("-evt_date")
    nbe=Event.objects.filter(state=False).count()
    return render(request,'Event/list.html',{'ll':list,'nbe':nbe})
class Affiche(LoginRequiredMixin,ListView):
    login_url='Person/login'
    model=Event
    template_name='Event/list.html'
    context_object_name="ll"
    ordering=["-evt_date",]
class Ajout(CreateView):
    model=Event
    form_class=EventForm
    template_name="Event/Ajout.html"
    success_url=reverse_lazy('Aff')
class Update(UpdateView):
    model=Event
    form_class=EventForm
    template_name="Event/Ajout.html"
    success_url=reverse_lazy('Aff')
class Details(DetailView):
    model=Event
class Delete(DeleteView):
    model=Event
    success_url=reverse_lazy('Aff')
def Participate(request,id):
    evt=Event.objects.get(id=id)
    user=Person.objects.get(cin=12345679)
    if user:
        particpation=participation_event.objects.create(event=evt,person=user)
        particpation.save()
        evt.nbe_participant+=1
        evt.save()
    return redirect('Aff')
def Cancel(request,id):
    evt=Event.objects.get(id=id)
    user=Person.objects.get(cin=12345679)
    if user:
        particpation=participation_event.objects.filter(event=evt,person=user)
        particpation.delete()
        evt.nbe_participant-=1
        evt.save()
    return redirect('Aff')
