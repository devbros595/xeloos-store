import logging

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

logger = logging.getLogger(__name__)


def send_order_confirmation_email(order):
    """
    Send an order confirmation email after successful payment.

    Returns True if the email was successfully sent.
    """

    # Never send confirmation for unpaid orders.
    if order.status != "paid":
        return False

    # Prevent duplicate emails.
    if order.order_confirmation_email_sent:
        return False

    if not order.email:
        logger.warning(
            "Order %s has no customer email address.",
            order.order_id,
        )
        return False

    context = {
        "order": order,
        "items": order.items.all(),
        "customer_name": order.name,
    }

    subject = f"Payment Confirmed - Xeloos Order #{order.order_id}"

    try:
        html_content = render_to_string(
            "emails/order_confirmation.html",
            context,
        )

        text_content = render_to_string(
            "emails/order_confirmation.txt",
            context,
        )

        email = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[order.email],
        )

        email.attach_alternative(
            html_content,
            "text/html",
        )

        sent = email.send(fail_silently=False)

        if sent == 1:
            order.order_confirmation_email_sent = True

            order.save(
                update_fields=[
                    "order_confirmation_email_sent",
                ]
            )

            logger.info(
                "Order confirmation email sent for order %s",
                order.order_id,
            )

            return True

    except Exception:
        logger.exception(
            "Failed to send order confirmation email for order %s",
            order.order_id,
        )

    return False
