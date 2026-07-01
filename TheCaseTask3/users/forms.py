from django import forms
from .models import UserName

class UserNameForm(forms.ModelForm):
    class Meta:
        model = UserName
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Введите ваше имя...',
                'required': True
            })
        }
        labels = {
            'name': 'Ваше имя'
        }
        error_messages = {
            'name': {
                'required': 'Поле имени обязательно для заполнения',
            }
        }
    
    def clean_name(self):
        name = self.cleaned_data.get('name')
        if name and not name.strip():
            raise forms.ValidationError('Имя не может состоять только из пробелов')
        return name.strip()