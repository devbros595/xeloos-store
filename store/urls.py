from . import views
from django.urls import path, reverse_lazy
from django.contrib.auth import views as auth_views

urlpatterns = [
    # =========================================================
    # HOME
    # =========================================================
    path("", views.index, name="index"),
    # =========================================================
    # STORE
    # =========================================================
    # Main catalogue page
    path(
        "xeloos-store/catalogue/",
        views.store_category,
        name="store-category",
    ),
    # Physical SIMs by country
    path(
        "xeloos-store/catalogue/<slug:slug>/",
        views.physicalSim_store,
        name="physical-sim-store",
    ),
    # eSIMs by category + country
    path(
        "xeloos-store/category/<slug:category_slug>/<slug:country_slug>/",
        views.eSIM_store,
        name="esim-country-store",
    ),
    # Digital product categories
    path(
        "xeloos-store/category/<slug:slug>/",
        views.category_store,
        name="category-store",
    ),
    # path(
    #     "xeloos-store/category/<slug:slug>/",
    #     views.internet_tools,
    #     name="internet-tools",
    # ),
    # path(
    #     "xeloos-store/category/<slug:slug>/",
    #     views.privacy_tools,
    #     name="privacy-tools",
    # ),
    # Individual product
    path(
        "xeloos-store/product/<slug:slug>/",
        views.product_detail,
        name="product-detail",
    ),
    # =========================================================
    # SERVICES / STATIC PAGES
    # =========================================================
    path("install-esim/", views.install_esim, name="install-esim"),
    path("xeloos-services/", views.services, name="services"),
    path("about-us/", views.about_us, name="about-us"),
    path(
        "frequently-asked-questions/",
        views.faqs,
        name="faqs",
    ),
    # =========================================================
    # AUTHENTICATION
    # =========================================================
    path(
        "auth/sign-up/",
        views.sign_up,
        name="sign_up",
    ),
    path(
        "auth/sign-in/",
        views.sign_in,
        name="sign_in",
    ),
    path(
        "auth/sign-out/",
        views.sign_out,
        name="sign_out",
    ),
    # =========================================================
    # LEGAL
    # =========================================================
    path(
        "terms-and-conditions/",
        views.terms_view,
        name="terms",
    ),
    path(
        "privacy-policy/",
        views.policy_view,
        name="policy",
    ),
    # =========================================================
    # ACCOUNT
    # =========================================================
    path(
        "profile/",
        views.user_profile_view,
        name="user_profile",
    ),
    path(
        "order-history/",
        views.order_history_view,
        name="user-order-history",
    ),
    path(
        "order/<str:order_id>/",
        views.order_detail_view,
        name="order_detail",
    ),
    path(
        "change-password/",
        views.change_password_view,
        name="change_password",
    ),
    path(
        "auth/password-reset/",
        auth_views.PasswordResetView.as_view(
            template_name="store/password_reset.html",
            email_template_name="store/password_reset_email.html",
            subject_template_name="store/password_reset_subject.txt",
            success_url=reverse_lazy("password_reset_done"),
        ),
        name="password_reset",
    ),
    path(
        "auth/password-reset/sent/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="store/password_reset_done.html",
        ),
        name="password_reset_done",
    ),
    path(
        "auth/reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="store/password_reset_confirm.html",
            success_url=reverse_lazy("password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
    path(
        "auth/reset/complete/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="store/password_reset_complete.html",
        ),
        name="password_reset_complete",
    ),
]
