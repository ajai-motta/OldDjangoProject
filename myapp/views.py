from django.shortcuts import render,get_object_or_404, redirect
from .models import Botanics
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages
from .forms import BotanicsForm,SearchForm


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


# Create your views here.
def home(request):
    return render(request,'home.html')


def abot_fn(request):
    return render(request,'about.html')

def abot_plant(request):
    plants = Botanics.objects.all()
    return render(request,'plant_list.html',{'plants': plants})




def edit_botanic(request,pk):
    # Get the object to edit

        plant = get_object_or_404(Botanics, pk=pk)  # Fetch the object to edit
        form=BotanicsForm(instance=plant)
        if request.method == 'POST':
            form = BotanicsForm(request.POST,instance=plant)
            if form.is_valid():
                form.save()
                return redirect('edit_page')  # Redirect after successful update
            else:
                form = BotanicsForm(instance=plant)
        return render(request,'edit_botanic.html',{'context':form})

def edit_botanic_page(request):
    plant=Botanics.objects.all()
    return render(request,'edit_page.html',{'plant':plant})







    

def ad_logout(request):
    logout(request)
    messages.success(request,('you are logged OUT!!'))
    return redirect('home')
def view(request,pk):
    plant=get_object_or_404(Botanics,pk=pk)
    return render(request,'view.html',{'plant':plant})

def search(request):
        query = request.GET.get('query')
        results = Botanics.objects.filter(plant_name__icontains=query) if query else []
        return render(request, 'search.html', {'query': query, 'results': results})
def index(request):
    return render(request,'index.html')
def add_form(request):
    if request.method == 'POST':
        form = BotanicsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_form') 
    else:
        form = BotanicsForm()

    return render(request, 'add_form.html', {'form': form})