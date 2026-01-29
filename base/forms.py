from django import forms
from .models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'نام',
                                           'class': 'w-full p-5 text-sm outline-none h-13 focus:border-theme dark:placeholder:text-white/40'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ایمیل',
                                             'class': 'w-full p-5 text-sm outline-none h-13 focus:border-theme dark:placeholder:text-white/40'}),
            'phone': forms.TextInput(attrs={'placeholder': 'تلفن',
                                            'class': 'w-full p-5 text-sm outline-none h-13 focus:border-theme dark:placeholder:text-white/40'}),
            'subject': forms.TextInput(attrs={'placeholder': 'موضوع',
                                              'class': 'w-full p-5 text-sm outline-none h-13 focus:border-theme dark:placeholder:text-white/40'}),
            'message': forms.Textarea(attrs={'placeholder': 'متن پیام',
                                             'class': 'w-full px-5 py-4 text-sm outline-none focus:border-theme dark:placeholder:text-white/40'})
        }
