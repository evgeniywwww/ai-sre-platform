# Import FastAPI framework (used to build HTTP APIs)
from fastapi import FastAPI

# Create an instance of the FastAPI application
# This object represents your web service
app = FastAPI()


# Define an HTTP GET endpoint for the root path "/"
# When a request comes на "/", FastAPI call this function
@app.get("/")
async def root():
    # This function is a request handler
    # It processes the incoming request and returns a response

    # Returning a Python dict
    # FastAPI automatically converts it to JSON response
    return {"message": "Hello World"}