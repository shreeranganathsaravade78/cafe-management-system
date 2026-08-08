GST_RATE = 0.05


def calculate_subtotal(orders):
    subtotal = 0
    
    for name,price,quantity in orders:
        subtotal += price*quantity
    
    return subtotal


def calculate_gst(subtotal):
    gst = subtotal*GST_RATE
    return gst

def calculate_total(subtotal,gst):

    total = subtotal + gst
    return total
    