import json
import urllib.request
import urllib.error
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.conf import settings
from django.db.models import Count, Avg
from django.utils import timezone
from .models import Service, Project, Article, Event, GalleryImage, Feedback, Inquiry
from .forms import (InquiryForm, ServiceForm, ProjectForm, ArticleForm,
                    EventForm, GalleryImageForm, FeedbackForm)


# ─── Public Views ────────────────────────────────────────────────────────────

def home(request):
    services = Service.objects.filter(is_featured=True)[:6]
    projects = Project.objects.filter(is_featured=True)[:3]
    feedbacks = Feedback.objects.filter(is_featured=True)[:6]
    articles = Article.objects.filter(is_published=True)[:3]
    stats = {
        'clients': 150,
        'projects': Project.objects.count() or 48,
        'countries': 32,
        'satisfaction': 98,
    }
    return render(request, 'public/home.html', {
        'services': services,
        'projects': projects,
        'feedbacks': feedbacks,
        'articles': articles,
        'stats': stats,
    })


def services_page(request):
    services = Service.objects.all()
    return render(request, 'public/services.html', {'services': services})


def projects_page(request):
    projects = Project.objects.all()
    industries = Project.objects.values_list('industry', flat=True).distinct()
    return render(request, 'public/projects.html', {'projects': projects, 'industries': industries})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    related = Project.objects.filter(industry=project.industry).exclude(pk=project.pk)[:3]
    return render(request, 'public/project_detail.html', {'project': project, 'related': related})


def articles_page(request):
    articles = Article.objects.filter(is_published=True)
    return render(request, 'public/articles.html', {'articles': articles})


def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug, is_published=True)
    related = Article.objects.filter(is_published=True).exclude(pk=article.pk)[:3]
    return render(request, 'public/article_detail.html', {'article': article, 'related': related})


def events_page(request):
    upcoming = Event.objects.filter(is_upcoming=True)
    past = Event.objects.filter(is_upcoming=False)
    gallery = GalleryImage.objects.all()[:20]
    return render(request, 'public/events.html', {
        'upcoming': upcoming, 'past': past, 'gallery': gallery
    })


def feedback_page(request):
    feedbacks = Feedback.objects.all()
    avg_rating = feedbacks.aggregate(avg=Avg('rating'))['avg'] or 0
    rating_dist = {i: feedbacks.filter(rating=i).count() for i in range(1, 6)}
    return render(request, 'public/feedback.html', {
        'feedbacks': feedbacks,
        'avg_rating': round(avg_rating, 1),
        'rating_dist': rating_dist,
        'total': feedbacks.count(),
    })


def contact_page(request):
    if request.method == 'POST':
        form = InquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your inquiry has been submitted. We will contact you within 24 hours.')
            return redirect('contact')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = InquiryForm()
    return render(request, 'public/contact.html', {'form': form})


# ─── Chatbot API Proxy ────────────────────────────────────────────────────────

@csrf_exempt
@require_POST
def chatbot_proxy(request):
    """Proxy chatbot requests to On-Demand API"""
    try:
        body = json.loads(request.body)
        user_message = body.get('message', '')
        session_id = body.get('session_id', 'default')

        api_key = settings.CHATBOT_API_KEY

        # Try On-Demand.io API
        payload = json.dumps({
            "endpointId": "predefined-openai-gpt4o",
            "query": user_message,
            "pluginIds": [],
            "responseMode": "sync"
        }).encode('utf-8')

        req = urllib.request.Request(
            f'https://api.on-demand.io/chat/v1/sessions/{session_id}/query',
            data=payload,
            headers={
                'Content-Type': 'application/json',
                'apikey': api_key,
            },
            method='POST'
        )

        with urllib.request.urlopen(req, timeout=15) as response:
            data = json.loads(response.read())
            answer = data.get('data', {}).get('answer', '')
            if answer:
                return JsonResponse({'reply': answer})

    except Exception:
        pass

    # Intelligent fallback responses
    reply = get_fallback_response(user_message)
    return JsonResponse({'reply': reply})


def get_fallback_response(message):
    msg = message.lower()
    if any(w in msg for w in ['service', 'offer', 'provide', 'solution']):
        return ("We offer a comprehensive suite of AI-powered solutions including:\n\n"
                "• **AI Virtual Assistants** – 24/7 intelligent customer support\n"
                "• **Process Automation** – Streamline repetitive workflows\n"
                "• **Predictive Analytics** – Data-driven business insights\n"
                "• **NLP & Computer Vision** – Advanced AI capabilities\n\n"
                "Would you like details on any specific service?")
    elif any(w in msg for w in ['price', 'cost', 'pricing', 'quote']):
        return ("Our pricing is tailored to your specific needs and scale. "
                "We offer flexible engagement models — project-based, retainer, and enterprise licensing.\n\n"
                "Please use our **Contact Us** page to request a personalised quote.")
    elif any(w in msg for w in ['contact', 'reach', 'speak', 'human', 'agent', 'person']):
        return ("I'll connect you with our team! Please visit our **Contact Us** page or:\n\n"
                "📧 info@businessaisolutions.com\n"
                "📞 +44 191 555 0100\n\n"
                "Our team responds within 24 hours.")
    elif any(w in msg for w in ['project', 'case study', 'work', 'portfolio']):
        return ("We've delivered 40+ successful AI projects across industries including healthcare, "
                "finance, retail, and manufacturing. Visit our **Past Projects** page to explore case studies.")
    elif any(w in msg for w in ['demo', 'trial', 'test']):
        return ("We'd love to show you what we can do! You can:\n\n"
                "1. Visit our **Contact Us** page to schedule a personalised demo\n"
                "2. Browse our **Projects** page for live examples\n\n"
                "Our demos are tailored to your industry and requirements.")
    elif any(w in msg for w in ['hello', 'hi', 'hey', 'good']):
        return ("Hello! Welcome to **Business AI Solutions**. 👋\n\n"
                "I'm your AI assistant. I can help you with information about our services, "
                "past projects, pricing, and how to get started.\n\n"
                "What can I help you with today?")
    else:
        return ("Thanks for reaching out! I'm the Business AI Solutions assistant.\n\n"
                "I can help you with:\n"
                "• Our AI services and solutions\n"
                "• Past project case studies\n"
                "• Pricing and demos\n"
                "• Getting in touch with our team\n\n"
                "What would you like to know?")


# ─── Admin Panel Views ────────────────────────────────────────────────────────

def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid credentials or insufficient permissions.')
    return render(request, 'admin_panel/login.html')


def admin_logout(request):
    logout(request)
    return redirect('admin_login')


@login_required
def admin_dashboard(request):
    stats = {
        'inquiries': Inquiry.objects.count(),
        'unread': Inquiry.objects.filter(is_read=False).count(),
        'services': Service.objects.count(),
        'projects': Project.objects.count(),
        'articles': Article.objects.count(),
        'events': Event.objects.count(),
        'feedbacks': Feedback.objects.count(),
    }
    recent_inquiries = Inquiry.objects.order_by('-submitted_at')[:5]
    monthly_data = []
    from django.db.models.functions import TruncMonth
    monthly = (Inquiry.objects
               .annotate(month=TruncMonth('submitted_at'))
               .values('month')
               .annotate(count=Count('id'))
               .order_by('month')[:6])
    for item in monthly:
        monthly_data.append({'month': item['month'].strftime('%b %Y'), 'count': item['count']})

    return render(request, 'admin_panel/dashboard.html', {
        'stats': stats,
        'recent_inquiries': recent_inquiries,
        'monthly_data': json.dumps(monthly_data),
    })


# ─── Inquiry Admin ────────────────────────────────────────────────────────────

@login_required
def admin_inquiries(request):
    inquiries = Inquiry.objects.all()
    return render(request, 'admin_panel/inquiries.html', {'inquiries': inquiries})


@login_required
def admin_inquiry_detail(request, pk):
    inquiry = get_object_or_404(Inquiry, pk=pk)
    inquiry.is_read = True
    inquiry.save()
    return render(request, 'admin_panel/inquiry_detail.html', {'inquiry': inquiry})


@login_required
def admin_inquiry_delete(request, pk):
    inquiry = get_object_or_404(Inquiry, pk=pk)
    if request.method == 'POST':
        inquiry.delete()
        messages.success(request, 'Inquiry deleted.')
    return redirect('admin_inquiries')


# ─── Generic CRUD Factory ─────────────────────────────────────────────────────

def make_crud_views(model, form_class, list_template, form_template, list_url, item_name):
    @login_required
    def list_view(request):
        items = model.objects.all()
        return render(request, list_template, {'items': items, 'item_name': item_name})

    @login_required
    def create_view(request):
        if request.method == 'POST':
            form = form_class(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, f'{item_name} created successfully.')
                return redirect(list_url)
        else:
            form = form_class()
        return render(request, form_template, {'form': form, 'item_name': item_name, 'action': 'Create'})

    @login_required
    def edit_view(request, pk):
        item = get_object_or_404(model, pk=pk)
        if request.method == 'POST':
            form = form_class(request.POST, request.FILES, instance=item)
            if form.is_valid():
                form.save()
                messages.success(request, f'{item_name} updated successfully.')
                return redirect(list_url)
        else:
            form = form_class(instance=item)
        return render(request, form_template, {'form': form, 'item_name': item_name, 'action': 'Edit', 'item': item})

    @login_required
    def delete_view(request, pk):
        item = get_object_or_404(model, pk=pk)
        if request.method == 'POST':
            item.delete()
            messages.success(request, f'{item_name} deleted.')
        return redirect(list_url)

    return list_view, create_view, edit_view, delete_view


# Generate CRUD views for each model
services_list, service_create, service_edit, service_delete = make_crud_views(
    Service, ServiceForm, 'admin_panel/services.html', 'admin_panel/item_form.html', 'admin_services', 'Service')

projects_list, project_create, project_edit, project_delete = make_crud_views(
    Project, ProjectForm, 'admin_panel/projects.html', 'admin_panel/item_form.html', 'admin_projects', 'Project')

articles_list, article_create, article_edit, article_delete = make_crud_views(
    Article, ArticleForm, 'admin_panel/articles.html', 'admin_panel/item_form.html', 'admin_articles', 'Article')

events_list, event_create, event_edit, event_delete = make_crud_views(
    Event, EventForm, 'admin_panel/events.html', 'admin_panel/item_form.html', 'admin_events', 'Event')

gallery_list, gallery_create, gallery_edit, gallery_delete = make_crud_views(
    GalleryImage, GalleryImageForm, 'admin_panel/gallery.html', 'admin_panel/item_form.html', 'admin_gallery', 'Gallery Image')

feedbacks_list, feedback_create, feedback_edit, feedback_delete = make_crud_views(
    Feedback, FeedbackForm, 'admin_panel/feedbacks.html', 'admin_panel/item_form.html', 'admin_feedbacks', 'Feedback')
