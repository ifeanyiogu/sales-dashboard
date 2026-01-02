from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model, authenticate, login, logout

User = get_user_model()
# Create your views here.
def loginView(request):
    if request.method == 'POST':
        try:
            username = request.POST.get("username", "").strip()
            password = request.POST.get("password", "").strip()
            
            if username == '' or password == '':
                raise Exception("Username and password are required")
            user = None
            if "@" in username:
                user = authenticate(request, email=username, password=password)
            else:
                user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
            else:
                raise Exception("invalid credentials")
                
            prev = request.session.get('prev', 'login_user').strip()
            del request.session['prev']
            return redirect(prev)
            
                    
        except Exception as e:
           return render(request, "users/login.html", {'error':str(e)}) 
    else:
        return render(request, "users/login.html", {})
        


        
def register(request):
    if request.method == 'POST':
        try:
            username = request.POST.get("username", "").strip()
            email = request.POST.get("email", "").strip()
            password = request.POST.get("password", "").strip()
            
            if username == '' or password == '':
                raise Exception("Username and password are required")
            if User.objects.filter(username=username).exists():
                raise Exception('username not available')
            if email and User.objects.filter(email=email).exists():
                raise Exception('user with email already exists')
            if "@" in username:
                raise Exception('special characters are not allowed in username')
            user = User.objects.create_user(username=username, password=password)
            if email:
                user.email = email
                user.save()
            login(request, user)
              
            prev = request.session.get('prev', 'login_user').strip()
            del request.session['prev']
            return redirect(prev)
            
                    
        except Exception as e:
           return render(request, "users/login.html", {'error':str(e)}) 
    else:
        return render(request, "users/login.html", {})
        
def logoutView(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            logout(request)
    return redirect("home")