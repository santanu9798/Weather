from django.shortcuts import render
import requests
import datetime

def index(request):
    api_key = 'a643ee362f026b3b63010fee2e9ab040'
    if request.method == 'POST':
        city = request.POST.get('city', 'Delhi')
    else:
        city = 'Delhi'

    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
    else:
        description = 'City not found'
        icon = '01d'
        temp = 'N/A'

    day = datetime.date.today()

    return render(request, 'index.html', {'description': description, 'icon': icon, 'temp': temp, 'city': city, 'day': day})