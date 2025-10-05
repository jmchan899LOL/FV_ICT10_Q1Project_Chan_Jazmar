from pyscript import display, document
# Function triggered by button click
# This function gathers user input and displays a thank-you message
#   with their name, email, and message
# e is the event object (not used here)
# e is passed automatically when the function is triggered by an event
# e is required even if not used
# e is a convention, you can name it anything
def send_message(e):
    name = document.getElementById("fullname").value
    email = document.getElementById("email").value
    message = document.getElementById("message").value
# Construct the response message
# Using f-string for formatting
# \n is used for new lines
    response = f"Thank you, {name}! We'll reply to your message at {email} soon.\n\nYour message:\n{message}"
    display(response, target="output")
