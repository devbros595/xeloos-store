from django.conf import settings
from django.core.mail import send_mail


def send_welcome_email(user):
    subject = "Welcome to Xeloos!"

    message = f"""
Hi 
{user.username},

Welcome to Xeloos!

Your Xeloos account has been successfully created.

We're excited to have you join us. You can now explore our connectivity
products, SIM cards, eSIMs, and other digital services.

If you need assistance, feel free to contact our support team.

Thank you for choosing Xeloos!

The Xeloos Team
"""

    html_message = f"""
    <div style="font-family: Arial, sans-serif; max-width: 600px; margin: auto; padding: 25px; color: #333;">
        <h2 style="color: #7B1730;">Welcome to Xeloos!</h2>

        <p>Hi {user.username},</p>

        <p>Your Xeloos account has been successfully created.</p>

        <p>We're excited to have you join us. You can now explore our
        connectivity products, SIM cards, eSIMs, and other digital services.</p>

        <p>If you need assistance, feel free to contact our support team.</p>

        <p>Thank you for choosing Xeloos!</p>

        <p><strong>The Xeloos Team</strong></p>
    </div>
    """

    return send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        html_message=html_message,
        fail_silently=False,
    )
