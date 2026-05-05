from django import forms
from django.conf import settings

class JSONListWidget(forms.Textarea):
    template_name = 'products/widgets/json_list.html'

    def __init__(self, attrs=None):
        default_attrs = {'class': 'json-list-widget-textarea'}
        if attrs:
            default_attrs.update(attrs)
        super().__init__(default_attrs)

    class Media:
        css = {
            'all': ('products/css/json_list_widget.css',)
        }
        js = ('products/js/json_list_widget.js',)
