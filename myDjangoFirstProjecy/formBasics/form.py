from operator import truediv
from django import forms
from .models import vegetable, stores, cityCountry, client

class vegetableForm(forms.ModelForm):
    store = forms.ModelChoiceField(
        queryset=stores.objects.all(),
        empty_label="Select a store",
        required=False
    )
    
    class Meta:
        model = vegetable
        fields = ['name', 'taste', 'price', 'description', 'store']


class clientForm(forms.ModelForm):
# You are creating a ModelForm
# This means:
# Django will automatically create form fields
# Validation & saving logic comes from the client model
    country = forms.ChoiceField(required=True)
    city = forms.ChoiceField(required=True)
#Are NOT model fields
# Exist only in the form
# Return strings after submission
# Must be handled manually in the view
# Render <select> dropdowns
# Validate that submitted value is in choices
    vegetable = forms.ModelMultipleChoiceField(
        queryset=vegetable.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple()
    )
#Multiple checkboxes
#Data comes from vegetable model
#Returns a QuerySet of vegetable objects
#Internally, Django uses a join table to store the relationship
# Django checks selected IDs
# Converts them to model instances
# Handles ManyToMany saving

    class Meta:
        model = client
        fields = ['name', 'email', 'phone', 'address', 'country', 'city', 'vegetable']   
# Which model to use (client)
# Which fields to include (name, email, phone, address, country, city, vegetable)
    def clean_phone(self):
# Django automatically calls this when: form.is_valid() is called         
        phone = self.cleaned_data.get('phone')
        # Retrieves submitted phone number
        if not phone.isdigit() or len(phone) != 10:
            # Only numbers
            # Exactly 10 digits
            raise forms.ValidationError("Phone number must be exactly 10 digits.")
            # Stops form validation
            # Error shown below phone field
        return phone


    def __init__(self, *args, **kwargs): # This is a special method that is called when the form is instantiated,when form = clientForm()
        # form = clientForm(request.POST)
        # Calls the parent class's __init__ method
        super().__init__(*args, **kwargs)
        # Initializes all default fields
        self.fields['city'].choices = [
            (c, c) for c in cityCountry.objects.values_list('name', flat=True).distinct()
        ]
#   Fetches city names from DB
# Removes duplicates
# Converts to:
# [('Delhi', 'Delhi'), ('Mumbai', 'Mumbai'), ('Chennai', 'Chennai')]

        self.fields['country'].choices = [
            (c, c) for c in cityCountry.objects.values_list('country', flat=True).distinct()
        ]
# Fetches country names from DB
# Removes duplicates
# Converts to:
# [('India', 'India'), ('USA', 'USA'), ('UK', 'UK')]


# Django Request Flow (Very Important)
# Page loads → __init__ runs
# Dropdowns populated
# User submits form
# __init__ runs again (POST)
# Django validates:
# Required fields
# Choice validity
# clean_phone()
# If valid → cleaned_data populated
