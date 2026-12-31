from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages
from .models import User, Customer


def ui_render(request):
    return render(request, 'signup.html')


def handle_signup(request):
    if request.method == 'GET':
        return ui_render(request)
    if request.method == 'POST':
        # Fetching data from the form
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        if User.objects.filter(email=email).exists():
            return HttpResponse(f'Account already exist with this email. Please try other email to register or use sign-in')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        # Processing or storing the data (example: returning as a response for now)

        user = User(username=username, password=password,
                    email=email, mobile=mobile, address=address)
        user.save()

        return HttpResponse(f"Sign Up successfull for Username: {username}")
    else:
        return HttpResponse("Invalid request")


def handle_login(request):
    if request.method == 'GET':
        return render(request, 'login.html')
    if request.method == 'POST':
        # Fetching data from the form
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        try:
            try:
                customer = Customer.objects.get(username=username)
                if check_password(password, customer.password):
                    return render(request, 'delivery/success.html', {'customer': customer})
                else:
                    messages.error(request, 'wrong password, Please Try Again')
                    return render(request, 'login.html')
            except:
                try:
                    if User.objects.filter(username=username).exists():
                        user = User.objects.get(username=username)
                        customer = Customer(username=username, password=make_password(password=password), email = email)
                        customer.save()
                        return render(request, 'delivery/success.html', {'customer': customer})
                    else:
                        raise Exception('User not found')
                except:
                    return HttpResponse('User not found please signup if you are new user')
        except Customer.DoesNotExist:
            return render(request, 'delivery/fail.html')
    else:
        return HttpResponse("Invalid request")
