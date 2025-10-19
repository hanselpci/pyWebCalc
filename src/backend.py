import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from fastapi.responses import FileResponse
from pydantic import BaseModel
import uvicorn
import const


def get_resource_path(relative_path):
    """Get the absolute path to a resource file, supporting bundled and dev environments"""

    is_compiled = '__compiled__' in globals()
    if is_compiled:
        # in bundled environment
        base_path = Path(__file__).parent
    else:
        # in dev environment
        base_path = Path(__file__).parent.parent

    # convert short name format to long name format when in bundled environment
    real_path = (base_path / relative_path).resolve()
    # print(f"is_compiled is {'set' if is_compiled else 'not set'}.")
    # print(f"Resource path for {relative_path}: {real_path}")
    return real_path

app = FastAPI(title="WebCalc API")

# allow all origins for CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root():
    return FileResponse(get_resource_path(os.path.join(const.WEB_DIR, "index.html")))

class Numbers(BaseModel):
    num1: float
    num2: float

@app.post("/api/add")
async def add_numbers(numbers: Numbers):
    """Add two numbers and return the result"""
    result = numbers.num1 + numbers.num2
    return {
        "result": result
    }

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}



def get_file_path(filename: str) -> Path:
    """Join the filename with the static directory path, preventing path traversal attacks"""
    # Normalize the path (e.g., avoid "../../etc/passwd" type attacks)
    # use resolve() to get the absolute path
    static_dir = get_resource_path(const.WEB_DIR)

    file_path =  (static_dir / filename).resolve()

    # Check if the file is within the static directory (prevent out-of-bound access)
    if not file_path.is_relative_to(static_dir):
        raise HTTPException(status_code=403, detail="Not authorized to access this file")
    return file_path

def get_media_type(filename: str) -> str:
    """Return the media_type based on the file extension"""
    suffix = Path(filename).suffix.lower()
    media_types = {
        ".html": "text/html",
        ".css": "text/css",
        ".js": "application/javascript",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".gif": "image/gif",
        ".svg": "image/svg+xml",
        ".txt": "text/plain",
        # Add more types as needed
    }
    # Default to octet-stream if unknown suffix
    return media_types.get(suffix, "application/octet-stream")

@app.get("/{file_path:path}")
async def serve_static_file(file_path: str = ""):
    """
     Serve static files from the web directory, supporting subdirectories (e.g., /css/style.css)
     If accessing the root path ("/"), it will return index.html by default.
    """
    # Handle root path, default to index.html
    if not file_path:
        file_path = "index.html"

    # Get the absolute file path
    try:
        file_path = get_file_path(file_path)
    except HTTPException as e:
        raise e

    # Check if the file exists
    if not file_path.exists() or not file_path.is_file():
        raise HTTPException(status_code=404, detail="File not found")

    # Read the file content
    try:
        with open(file_path, "rb") as f:
            content = f.read()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to read file: {str(e)}") from e

    # Return the file content (with media_type auto-detected)
    return Response(
        content=content,
        media_type=get_media_type(file_path.name)
    )



if __name__ == "__main__":
    uvicorn.run(app, host=const.HOST, port=const.PORT)
