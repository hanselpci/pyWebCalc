import threading
import time
import sys
import os
import webview
from backend import app
import uvicorn

def run_server():
    """Run the FastAPI server in a separate thread"""
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="error")

def get_resource_path(relative_path):
    """Get the absolute path to a resource file, supporting bundled and dev environments"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

class Api:
    def __init__(self):
        self.window = None

    def set_window(self, window):
        self.window = window

def create_window():
    """Create and configure the webview window"""

    # Ensure the backend server has started
    time.sleep(1)

    # Get the HTML file path
    html_file = get_resource_path("web/index.html")

    # Check if the file exists
    if not os.path.exists(html_file):
        print(f"Warning: HTML file not found: {html_file}")
        # Create a simple fallback HTML
        html_content = """
        <html>
            <body>
                <h1>Calculator App</h1>
                <p>HTML file not found. Please check the build process.</p>
            </body>
        </html>
        """
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)

    api = Api()

    window = webview.create_window(
        'Number Addition Calculator',
        url=html_file,
        js_api=api,
        width=500,
        height=700,
        resizable=False,
        background_color='#FFFFFF'
    )

    api.set_window(window)
    return window

if __name__ == '__main__':
    # Create and start the backend server thread
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    # Create the GUI window
    main_window = create_window()

    # Start the webview
    webview.start(debug=False)