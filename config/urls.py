from django.contrib import admin
from django.urls import path, include, re_path
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import views as auth_views
from users.views import register

urlpatterns = [

    # ADMIN
    path('admin/', admin.site.urls),

    # APP USERS
    path('users/', include('users.urls')),

    # BLOG (AQUÍ CONECTAMOS TODO LO QUE HICIMOS)
    path('blog/', include('blog.urls')),

    # LOGIN (pantalla principal)
    path(
        '',
        LoginView.as_view(
            template_name='login.html'
        ),
        name='login'
    ),

    # LOGOUT
    path(
        'logout/',
        LogoutView.as_view(),
        name='logout'
    ),

    # REGISTER
    path(
        'register/',
        register,
        name='register'
    ),

    # PASSWORD RESET

    # Paso 1: formulario email
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='registration/password_reset.html',
            email_template_name='registration/password_reset_email.html',
            subject_template_name='registration/password_reset_subject.txt',
        ),
        name='password_reset'
    ),

    # Paso 2
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='registration/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    # Paso 3
    re_path(
        r'^password-reset-confirm/(?P<uidb64>[0-9A-Za-z_\-]+)/(?P<token>[0-9A-Za-z\-\_\=]+)/$',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='registration/password_reset_confirm.html',
        ),
        name='password_reset_confirm'
    ),

    # Paso 4
    path(
        'password-reset-complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='registration/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
]