import random

from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)


from django.contrib.auth.models import User

from django.contrib.auth import (
    authenticate,
    login,
    logout
)

from django.contrib.auth.decorators import login_required

from .models import (
    Profile,
    Ride,
    OTP
)


def home(request):
    return render(request, 'home.html')


# REGISTER

def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']
        phone = request.POST['phone']
        role = request.POST['role']

        if User.objects.filter(
            username=username
        ).exists():

            return render(
                request,
                'register.html',
                {
                    'error':
                    'Username already exists'
                }
            )

        user = User.objects.create_user(
            username=username,
            password=password
        )

        Profile.objects.create(
            user=user,
            phone_number=phone,
            role=role
        )

        return redirect('send_otp')

    return render(
        request,
        'register.html'
    )


# LOGIN

def loginuser(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:

            login(request, user)

            return redirect('home')

        return render(
            request,
            'login.html',
            {
                'error':
                'Invalid Username or Password'
            }
        )

    return render(
        request,
        'login.html'
    )


# LOGOUT

def logoutuser(request):

    logout(request)

    return redirect('login')


# SEND OTP

def send_otp(request):

    if request.method == 'POST':

        phone = request.POST['phone']

        otp = str(
            random.randint(
                100000,
                999999
            )
        )

        OTP.objects.create(
            phone_number=phone,
            otp=otp
        )

        request.session['phone'] = phone

        print("\n")
        print("OTP =", otp)
        print("\n")

        return redirect(
            'verify_otp'
        )

    return render(
        request,
        'send_otp.html'
    )


# VERIFY OTP

def verify_otp(request):

    if request.method == 'POST':

        entered_otp = request.POST['otp']

        phone = request.session.get(
            'phone'
        )

        otp_record = OTP.objects.filter(
            phone_number=phone,
            otp=entered_otp
        ).last()

        if otp_record:

            otp_record.is_verified = True

            otp_record.save()

            return redirect('home')

        return render(
            request,
            'verify_otp.html',
            {
                'error':
                'Invalid OTP'
            }
        )

    return render(
        request,
        'verify_otp.html'
    )


# CUSTOMER

@login_required
def book_ride(request):

    if request.method == 'POST':

        Ride.objects.create(
            customer=request.user,
            pickup_location=request.POST[
                'pickup_location'
            ],
            drop_location=request.POST[
                'drop_location'
            ],
            fare=150
        )

        return redirect(
            'my_rides'
        )

    return render(
        request,
        'book_ride.html'
    )


@login_required
def my_rides(request):

    rides = Ride.objects.filter(
        customer=request.user
    )

    return render(
        request,
        'my_rides.html',
        {
            'rides': rides
        }
    )


# DRIVER

@login_required
def available_rides(request):

    rides = Ride.objects.filter(
        status='REQUESTED'
    )

    return render(
        request,
        'available_rides.html',
        {
            'rides': rides
        }
    )


@login_required
def accept_ride(
    request,
    ride_id
):

    ride = get_object_or_404(
        Ride,
        id=ride_id
    )

    ride.driver = request.user

    ride.status = 'ACCEPTED'

    ride.save()

    return redirect(
        'driver_rides'
    )


@login_required
def driver_rides(request):

    rides = Ride.objects.filter(
        driver=request.user
    )

    return render(
        request,
        'driver_rides.html',
        {
            'rides': rides
        }
    )


@login_required
def update_status(
    request,
    ride_id,
    status
):

    ride = Ride.objects.get(
        id = ride_id
    )
    ride.status = status
    ride.save()
    return redirect(
        'driver_rides'
    )