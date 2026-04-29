from .models import Inquiry

def admin_context(request):
    """Inject unread inquiry count into all templates."""
    if request.user.is_authenticated and request.user.is_staff:
        return {'unread_count': Inquiry.objects.filter(is_read=False).count()}
    return {'unread_count': 0}
