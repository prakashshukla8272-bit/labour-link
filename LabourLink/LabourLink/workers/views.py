from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from .models import Worker


# HOME
def home(request):
    return render(request, 'index.html')


# SIGNUP
def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        user = User.objects.create_user(username=username, password=password)
        login(request, user)

        return redirect('home')

    return render(request, 'signup.html')


# LOGIN
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')


# REGISTER WORKER
@login_required
def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        work_type = request.POST.get('work_type')
        city = request.POST.get('city')
        daily_rate = request.POST.get('daily_rate')

        id_type = request.POST.get('id_type')
        id_number = request.POST.get('id_number')
        id_proof = request.FILES.get('id_proof')

        Worker.objects.create(
            name=name,
            phone=phone,
            work_type=work_type,
            city=city,
            daily_rate=daily_rate,
            id_type=id_type,
            id_number=id_number,
            id_proof=id_proof,
            is_verified=False
        )

        messages.success(request, "Worker registered successfully. Verification pending.")
        return redirect('search')

    return render(request, 'register.html')


# SEARCH
def search_workers(request):
    city = request.GET.get('city')
    work_type = request.GET.get('work_type')

    workers = Worker.objects.filter(is_verified=True)

    if city:
        workers = workers.filter(city__icontains=city)

    if work_type:
        workers = workers.filter(work_type__icontains=work_type)

    return render(request, 'search.html', {'workers': workers})