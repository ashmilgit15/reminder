from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.utils import timezone
from .models import Reminder
from .forms import ReminderForm


def reminder_list(request):
    reminders = Reminder.objects.order_by("remind_at")
    return render(request, "reminders/list.html", {"reminders": reminders})


def reminder_create(request):
    if request.method == "POST":
        form = ReminderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("reminder_list"))
    else:
        form = ReminderForm()
    return render(request, "reminders/form.html", {"form": form, "mode": "create"})


def reminder_update(request, pk: int):
    reminder = get_object_or_404(Reminder, pk=pk)
    if request.method == "POST":
        form = ReminderForm(request.POST, instance=reminder)
        if form.is_valid():
            form.save()
            return redirect(reverse("reminder_list"))
    else:
        form = ReminderForm(instance=reminder)
    return render(request, "reminders/form.html", {"form": form, "mode": "edit", "reminder": reminder})


def reminder_delete(request, pk: int):
    reminder = get_object_or_404(Reminder, pk=pk)
    if request.method == "POST":
        reminder.delete()
        return redirect(reverse("reminder_list"))
    return render(request, "reminders/confirm_delete.html", {"reminder": reminder})
