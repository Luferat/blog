# blog\context_processors.py

from django.contrib.sites.models import Site


def site_globals(request):
    site = Site.objects.get_current()
    return {
        'ownername': 'Joca da Silva',
        'show_aside': True,
        'site_name': site.name,
        'site_domain': site.domain
    }
