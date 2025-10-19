import threading
import time
import webview
import uvicorn
from backend import app
import const

BACKEND_SERVER = None

def run_server(host=const.HOST, port=const.PORT):
    """Run the FastAPI server in a separate thread"""
    global BACKEND_SERVER
    config = uvicorn.Config(app, host=host, port=port, log_level="error")
    BACKEND_SERVER = uvicorn.Server(config)
    BACKEND_SERVER.run()


if __name__ == '__main__':
    # Create and start the backend server thread
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()

    time_out = 10  # seconds
    start_time = time.time()
    while (BACKEND_SERVER is None) or (not BACKEND_SERVER.started):
        if (time.time() - start_time) > time_out:
            print("Error: Backend server did not start within timeout period.")
            exit(1)
        time.sleep(0.1)

    # Create the GUI window
    main_window = webview.create_window(
        'Web Calculator',
        url=const.SERVER_URL,
        width=const.WIN_WIDTH,
        height=const.WIN_HEIGHT,
        resizable=True
    )

    # Start the webview
    webview.start(debug=False)
