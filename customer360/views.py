from django.shortcuts import render, redirect
from datetime import date, timedelta
from .models import *
from django.db.models import Count

def index(request):
    customers = Customer.objects.all()
    context = {"customers": customers}
    return render(request, 'index.html', context)

def create_customer(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')

        Customer.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone_number=phone,
            address=address
        )
        msg = "Customer added successfully!"
        return render(request, 'add.html', {'msg': msg})
    
    return render(request, 'add.html')

def summary(request):
    thirty_days_ago = date.today() - timedelta(days=30)
    interactions = Interaction.objects.filter(interaction_date__gte=thirty_days_ago)

    count = len(interactions)
    interactions = interactions.values('channel').annotate(total=Count('channel')).order_by('channel')
    context = {
        'interactions': interactions,
        'count': count
    }

    return render(request, 'summary.html', context)

def interact(request, customer_id):
    channels = Interaction.CHANNEL_CHOICES
    directions = Interaction.DIRECTION_CHOICES
    context = {
        'channels': channels,
        'directions': directions,
    }

    if request.method == 'POST':

        channel = request.POST.get('channel')
        direction = request.POST.get('direction')
        interaction_date = request.POST.get('interaction_date')
        summary = request.POST.get('summary')

        customer = Customer.objects.get(id=customer_id)
        interaction = Interaction.objects.create(
            customer=customer,
            channel=channel,
            direction=direction,
            interaction_date = date.today(),
            summary=summary
        )

        interaction.save()
        msg = "Interaction added successfully!"
        context['msg'] = msg
        return render(request, 'interact.html', context=context)
    
    return render(request, 'interact.html', context=context)




