from pyscript import document, display

# This is used to store item prices
prices = {
    "burger": 85,
    "eggs": 15,
    "fries": 50,
    "pizza": 180,
    "pancakes": 70
}

# Function triggered by button click
def calculate_order(e):
    # Gathers customer info from input fields
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value

    # Initialize total price and list for ordered items
    total = 0 # This is a local variable to store total price
    ordered = [] # This is a local list to store ordered items
    


    # For is used to loop through the prices dictionary
    for item, price in prices.items():
        if document.getElementById(item).checked:  # True if checkbox is ticked
            ordered.append(item)  # Adds to list of ordered items
            total += price        # Adds the price to total

    # Using \t and \n for alignment
    summary = f"""Order Summary \n
Name\t: {name}\n
Address\t: {address}\n 
Contact\t: {contact}\n
Total\t: ₱{total}\n 
"""

    # Display the summary inside the <pre id="output"></pre>
    display(summary, target="output")
