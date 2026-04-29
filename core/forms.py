from django import forms
from .models import Inquiry, Service, Project, Article, Event, GalleryImage, Feedback


class InquiryForm(forms.ModelForm):
    class Meta:
        model = Inquiry
        fields = ['name', 'email', 'phone', 'company', 'country', 'job_title', 'job_details']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Full Name *', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email Address *', 'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone Number *', 'class': 'form-input'}),
            'company': forms.TextInput(attrs={'placeholder': 'Company Name *', 'class': 'form-input'}),
            'country': forms.TextInput(attrs={'placeholder': 'Country *', 'class': 'form-input'}),
            'job_title': forms.TextInput(attrs={'placeholder': 'Job Title *', 'class': 'form-input'}),
            'job_details': forms.Textarea(attrs={'placeholder': 'Describe your requirements...', 'class': 'form-input', 'rows': 5}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '')
        digits = ''.join(filter(str.isdigit, phone))
        if len(digits) < 7:
            raise forms.ValidationError("Please enter a valid phone number.")
        return phone


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'slug', 'short_description', 'full_description', 'icon', 'image', 'is_featured', 'order']
        widgets = {
            'short_description': forms.Textarea(attrs={'rows': 3}),
            'full_description': forms.Textarea(attrs={'rows': 6}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'slug', 'client_name', 'industry', 'short_description', 'full_description',
                  'challenge', 'solution', 'outcome', 'image', 'technologies', 'year', 'is_featured']
        widgets = {
            'short_description': forms.Textarea(attrs={'rows': 3}),
            'full_description': forms.Textarea(attrs={'rows': 6}),
            'challenge': forms.Textarea(attrs={'rows': 4}),
            'solution': forms.Textarea(attrs={'rows': 4}),
            'outcome': forms.Textarea(attrs={'rows': 4}),
        }


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'slug', 'excerpt', 'content', 'image', 'author', 'category', 'read_time', 'is_published']
        widgets = {
            'excerpt': forms.Textarea(attrs={'rows': 3}),
            'content': forms.Textarea(attrs={'rows': 12}),
        }


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'location', 'event_date', 'is_upcoming', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'event_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }


class GalleryImageForm(forms.ModelForm):
    class Meta:
        model = GalleryImage
        fields = ['event', 'title', 'image']


class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['client_name', 'company', 'role', 'rating', 'review', 'avatar', 'is_featured']
        widgets = {
            'review': forms.Textarea(attrs={'rows': 5}),
        }
