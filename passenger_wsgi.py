import sys, os
sys.path.insert(0, '/home/hightech/public_html/quantum')
os.environ['DJANGO_SETTINGS_MODULE'] = 'quantum.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
