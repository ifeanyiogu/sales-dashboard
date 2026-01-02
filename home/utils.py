from django.shortcuts import redirect
from functools import wraps


def require_login(view_func):
    
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        user = request.user
        if user.is_authenticated:
            return view_func(request, *args, **kwargs)
        prev = request.build_absolute_uri()
        request.session['prev'] = prev
        return redirect('login_user')
    return wrapper
    
    