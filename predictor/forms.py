from django import forms

class CalorieForm(forms.Form):
    age = forms.IntegerField(label="Age")
    gender = forms.ChoiceField(label="Gender", choices=[("male", "Male"), ("female", "Female")])
    weight = forms.FloatField(label="Weight (kg)")
    height = forms.FloatField(label="Height (cm)")
    activity = forms.FloatField(label="Activity Level (1-10)")
