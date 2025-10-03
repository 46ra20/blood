from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .forms import RegistrationForm

def registration_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            # Process the form data (e.g., save to database)
            print(form.cleaned_data)
            return HttpResponse("Registration successful!")
    else:
        form = RegistrationForm()
    template = loader.get_template('../Template/registration.html')
    return HttpResponse(template.render())
