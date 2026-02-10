from django.conf import settings
from django_hosts import patterns, host


host_patterns = patterns('',
    host(r'www', settings.ROOT_URLCONF, name='www'),
    host(r'admin', 'src.adminurls', name='admin'),
    host(r'account', 'core.urls', name='account'),
    host(r'staff', 'staff.urls', name='staff'),
)