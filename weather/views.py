from django.shortcuts import render
import datetime
import requests
# Create your views here.

def home(request):
    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Mumbai'   
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=716f4c8bdf99d498ea1a667a830cbed4'
    PARAMS = {'units': 'metric'}
    data = requests.get(url,PARAMS).json()
    description = data['weather'][0]['description']
    icon = data['weather'][0]['icon']
    temp = data['main']['temp']
    main = data['weather'][0]['main']
    temp_max = data['main']['temp_max']
    temp_min = data['main']['temp_min']
    humidity = data['main']['humidity']
    visibility = data['visibility']
    wind = data['wind']['speed']
    clouds = data['clouds']
    today = datetime.date.today()
    day = today.strftime('%A, %B %d, %Y')  # Will display like "Wednesday, October 25, 2025"
    country = data['sys']['country']
    
    return render(request, 'weather/home.html', {
        'description': description,
        'icon': icon,
        'temp': temp,
        'day': day,
        'city': city,
        'main': main,
        'temp_max': temp_max,
        'temp_min': temp_min,
        'humidity': humidity,
        'visibility': visibility,
        'wind': wind,
        'clouds': clouds,
        'country': country,
        
    })