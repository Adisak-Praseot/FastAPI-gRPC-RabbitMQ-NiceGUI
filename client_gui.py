# client_gui.py

from nicegui import ui  # Import NiceGUI for UI.
import requests  # Import requests for HTTP POST.

@ui.page('/')  # Define root page.
async def home():  # Async function for page.
    title_input = ui.input('Book Title')  # Input for title.
    amount_input = ui.input('Amount').props('type=number')  # Input for amount (number).
    async def send_order():  # Function to send order.
        data = {'title': title_input.value, 'amount': amount_input.value}  # Prepare form data.
        response = requests.post('http://localhost:8000/order', data=data)  # POST to Front Service.
        ui.notify(response.json()['status'])  # Show notification with status.
    ui.button('Place Order', on_click=send_order)  # Button to trigger send.

ui.run(port=8080)  # Run NiceGUI on port 8080.
