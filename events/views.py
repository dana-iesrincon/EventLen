from django.shortcuts import get_object_or_404, render

from .models import Event

from django.db.models import Q
from django.utils.dateparse import parse_date


def event_list(request):
    events = Event.objects.filter(active=True).order_by("date", "time")

    search = request.GET.get("search", "").strip()
    category = request.GET.get("category", "")
    date = request.GET.get("date", "")

    date_error = False

    if search:
        events = events.filter(
            Q(title__icontains=search)
            | Q(description__icontains=search)
        )

    if category:
        events = events.filter(category=category)

    if date:
        try:
            selected_date = parse_date(date)
        except ValueError:
            selected_date = None

        if selected_date is not None:
            events = events.filter(date=selected_date)
        else:
            date_error = True

    return render(
        request,
        "events/event_list.html",
        {
            "events": events,
            "categories": Event.CATEGORY_CHOICES,
            "search": search,
            "category": category,
            "date": date,
            "date_error": date_error,
        },
    )


def event_detail(request, event_id):
    event = get_object_or_404(
        Event,
        id=event_id,
        active=True,
    )

    active_reservations = event.reservations.filter(active=True).count()

    available_places = event.capacity - active_reservations

    resources = event.resources.filter(active=True)

    user_has_reservation = False

    if request.user.is_authenticated:
        user_has_reservation = event.reservations.filter(
            user=request.user,
            active=True,
        ).exists()

    return render(
        request,
        "events/event_detail.html",
        {
            "event": event,
            "available_places": available_places,
            "user_has_reservation": user_has_reservation,
            "resources": resources,
        },
    )
    