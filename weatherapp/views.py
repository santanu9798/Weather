import requests
import datetime
from django.shortcuts import render
from django.conf import settings


def index(request):
    weather_data = None
    error = None
    city = ''

    if request.method == 'POST':
        city = request.POST.get('city', '').strip()
        if city:
            api_key = 'a643ee362f026b3b63010fee2e9ab040'
            # Using the forecast endpoint for multi-day data
            url = f'https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric'
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    
                    # Current weather is the first item in the list
                    current = data['list'][0]
                    
                    # Extract forecast (one reading per day, every 8th item is 24 hours later)
                    forecast_data = []
                    for entry in data['list'][0:40:8]:
                        date_obj = datetime.datetime.fromtimestamp(entry['dt'])
                        forecast_data.append({
                            'day': date_obj.strftime('%a'),
                            'temp': round(entry['main']['temp']),
                            'icon': entry['weather'][0]['icon'],
                            'desc': entry['weather'][0]['description'],
                        })

                    weather_data = {
                        'city': data['city']['name'],
                        'temperature': round(current['main']['temp']),
                        'description': current['weather'][0]['description'],
                        'icon': current['weather'][0]['icon'],
                        'humidity': current['main']['humidity'],
                        'wind_speed': current['wind']['speed'],
                        'feels_like': round(current['main']['feels_like']),
                        'forecast': forecast_data,
                    }
                elif response.status_code == 404:
                    error = f'City "{city}" not found. Please try again.'
                else:
                    error = 'Unable to fetch weather data. Please check your API key.'
            except requests.exceptions.ConnectionError:
                error = 'No internet connection. Please try again.'
            except requests.exceptions.Timeout:
                error = 'Request timed out. Please try again.'
            except Exception as e:
                error = 'Something went wrong. Please try again.'

    context = {
        'weather_data': weather_data,
        'error': error,
        'city': city,
    }
    return render(request, 'index.html', context)
