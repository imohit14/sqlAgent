def get_schema():
    return """
    Tables:

    customers(id, name, region, country, signup_date)

    sales(id, region, country, product, category,
          revenue, quantity, order_date, customer_id)
    """