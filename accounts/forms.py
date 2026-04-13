from django import forms
from django.contrib.auth.forms import UserCreationForm
from accounts.models import User

class CustomUserCreationForm(UserCreationForm):
    ROLE_CHOICES = [
        ('customer', 'Customer'),
        ('restaurant', 'Restaurant Owner'),
    ]
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.RadioSelect)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email',)

    def save(self, commit=True):
        user = super().save(commit=False)
        role = self.cleaned_data.get('role')
        if role == 'customer':
            user.is_customer = True
        elif role == 'restaurant':
            user.is_restaurant = True
            
        if commit:
            user.save()
        return user
