"""Request handler. The tainted display name enters here and leaves for another module."""
from render import render_profile


def handle_profile_page(request):
    display_name = request["query"]["name"]
    return render_profile(display_name)
