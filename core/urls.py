from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('products/', views.products, name='products'),
    path('franchise/', views.franchise, name='franchise'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
    path('why-us/', views.why_us, name='why_us'),
path('team/', views.team, name='team'),
path('varieties/', views.varieties, name='varieties'),
path('process/', views.process, name='process'),
path('order/', views.order, name='order'),
path('order/success/<str:order_id>/', views.order_success, name='order_success'),
path('apply/', views.apply_view, name='apply'),
path(
    'franchise/success/',
    views.franchise_success,
    name='franchise_success'
),



path('button/', views.button, name='button'),
path('oyster/', views.oyster, name='oyster'),
    path('milky/', views.milky, name='milky'),
    path('shiitake', views.shiitake, name='shiitake'),
    path('reishi/', views.reishi, name='reishi'),
    path('mane/', views.mane, name='mane'),
]