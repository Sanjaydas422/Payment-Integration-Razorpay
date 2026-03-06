from django.urls import path
from .import views
urlpatterns = [
    path('coffee_payment',views.coffee_payment,name='coffee_payment'),
    path('payment',views.payment_status,name='payment_status')

]