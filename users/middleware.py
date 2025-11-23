from django.utils.deprecation import MiddlewareMixin
from .models import AuthToken

class TokenAuthMiddleware(MiddlewareMixin):
    def process_request(self, request):
        token = request.headers.get("Authorization")

        if not token:
            request.user = None
            return

        try:
            auth = AuthToken.objects.get(token=token)
            request.user = auth.user
        except AuthToken.DoesNotExist:
            request.user = None
