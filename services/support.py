def get_response(query):

    query = query.lower()

    if "return" in query:
        return "Products can be returned within 30 days of delivery."

    elif "refund" in query:
        return "Refunds are processed within 5-7 business days."

    elif "shipping" in query:
        return "Shipping usually takes 3-5 business days."

    elif "cancel" in query:
        return "Orders can be cancelled before shipment."

    return "Sorry, I couldn't find information about that."