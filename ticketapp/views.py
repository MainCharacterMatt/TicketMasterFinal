from django.shortcuts import redirect, render, get_object_or_404
from .models import FavoriteEvent
import requests

#Favorite an event
def favorite_event(request, event_id):
    event_name = request.GET.get("name", "Unknown Event")

    FavoriteEvent.objects.get_or_create(
        event_id=event_id,
        defaults={"event_name": event_name}
    )

    return redirect(request.META.get('HTTP_REFERER', '/'))

#Search events
def search_events(request):
    api_key = "VHEVMlfJqA0xQDtN3K5ePbIEA14voB6s"
    classification = request.GET.get('classification', '')
    city = request.GET.get('city', '')

    url = "https://app.ticketmaster.com/discovery/v2/events.json"
    params = {
        "apikey": api_key,
        "classificationName": classification,
        "city": city,
        "sort": "date,asc",
    }

    events = []
    error = None

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        events_raw = data.get('_embedded', {}).get('events', [])

        for event in events_raw:
            event_id = event.get('id')

            favorite = FavoriteEvent.objects.filter(event_id=event_id).first()

            events.append({
                'id': event_id,
                'name': event.get('name', 'No Name'),
                'url': event.get('url', '#'),
                'image': event.get('images', [{}])[0].get('url'),
                'date': event.get('dates', {}).get('start', {}).get('localDate'),
                'time': event.get('dates', {}).get('start', {}).get('localTime'),
                'venue_name': event.get('_embedded', {}).get('venues', [{}])[0].get('name'),
                'venue_city': event.get('_embedded', {}).get('venues', [{}])[0].get('city', {}).get('name'),
                'venue_state': event.get('_embedded', {}).get('venues', [{}])[0].get('state', {}).get('name'),
                'address': event.get('_embedded', {}).get('venues', [{}])[0].get('address', {}).get('line1'),

                'is_favorite': favorite is not None,
                'favorite_id': favorite.id if favorite else None
            })

        events.sort(key=lambda e: not e['is_favorite'])

    except requests.RequestException:
        error = "Could not fetch events from Ticketmaster."

    context = {
        "events": events,
        "error": error,
        "classification": classification,
        "city": city,
    }
    return render(request, "ticketmaster.html", context)

def favorites_list(request):
    favorites = FavoriteEvent.objects.all()
    return render(request, "favorites.html", {"favorites": favorites})

def edit_favorite(request, pk):
    favorite = get_object_or_404(FavoriteEvent, id=pk)

    if request.method == "POST":
        favorite.notes = request.POST.get("note", "")
        favorite.save()
        return redirect("favorite_list")

    return render(request, "editFavorite.html", {"favorite": favorite})

def delete_favorite(request, id):
    favorite = get_object_or_404(FavoriteEvent, id=id)
    favorite.delete()
    return redirect(request.META.get('HTTP_REFERER', '/'))