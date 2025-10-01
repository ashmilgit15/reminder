from django import forms
from .models import Reminder


class ReminderForm(forms.ModelForm):
    class Meta:
        model = Reminder
        fields = ["title", "remind_at", "description"]
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "block w-full rounded-md border-gray-300 focus:border-indigo-500 focus:ring-indigo-500",
                "placeholder": "Reminder title",
            }),
            "remind_at": forms.DateTimeInput(attrs={
                "type": "datetime-local",
                "class": "block w-full rounded-md border-gray-300 focus:border-indigo-500 focus:ring-indigo-500",
            }),
            "description": forms.Textarea(attrs={
                "rows": 4,
                "class": "block w-full rounded-md border-gray-300 focus:border-indigo-500 focus:ring-indigo-500",
                "placeholder": "Optional description",
            }),
        }
