from order import take_order
from billing import calculate_subtotal, calculate_gst,calculate_total
from receipt import print_receipt,save_receipt

orders = take_order()


if orders:
    subtotal = calculate_subtotal(orders)
    gst = calculate_gst(subtotal)
    total = calculate_total(subtotal,gst)
    
    print_receipt(orders,subtotal,gst,total)
    save_receipt(orders,subtotal,gst,total)
    
    print("\nReceipt saved successfully.")

else:
    print("\n No items ordered.ō")
    
    