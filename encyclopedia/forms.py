from django import forms

class PageForm(forms.Form):
    title = forms.CharField(label="New title", max_length=100)
    content = forms.CharField(label="Content") 