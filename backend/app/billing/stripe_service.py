import stripe
import os

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

def create_checkout_session(price_id: str, customer_email: str):
    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        mode="subscription",
        line_items=[{
            "price": price_id,
            "quantity": 1,
        }],
        customer_email=customer_email,
        success_url=os.getenv("FRONTEND_URL") + "/success",
        cancel_url=os.getenv("FRONTEND_URL") + "/cancel",
    )
    return session.url
