import requests
import json
from typing import Dict, Any, Optional
from strands import tool

@tool
def fetch_data(
    url: str,
    method: str = "GET",
    headers: Optional[Dict[str, str]] = None,
    params: Optional[Dict[str, Any]] = None,
    data: Optional[Dict[str, Any]] = None,
    timeout: int = 30
) -> Dict[str, Any]:
    """
    Make an HTTP request to fetch data from an API endpoint.

    This tool provides a flexible way to make HTTP requests to various APIs
    and web services. It supports different HTTP methods, custom headers,
    query parameters, and request bodies.

    Args:
        url: The URL endpoint to make the request to
        method: HTTP method to use (GET, POST, PUT, DELETE, etc.)
        headers: Optional dictionary of HTTP headers to include
        params: Optional dictionary of query parameters
        data: Optional dictionary of data to send in request body (for POST/PUT)
        timeout: Request timeout in seconds (default: 30)

    Returns:
        Dict containing status and response content in the format:
        {
            "status": "success|error",
            "content": [{"text": "Response data or error message"}],
            "response_code": 200,
            "response_headers": {...}
        }
    """

    try:
        # Set default headers
        default_headers = {
            'User-Agent': 'Python-Fetch-Tool/1.0',
            'Accept': 'application/json, text/plain, */*'
        }

        # Merge with custom headers if provided
        if headers:
            default_headers.update(headers)

        # Make the HTTP request
        response = requests.request(
            method=method.upper(),
            url=url,
            headers=default_headers,
            params=params,
            json=data if data else None,
            timeout=timeout
        )

        # Try to parse JSON response, fall back to text
        try:
            response_data = response.json()
        except json.JSONDecodeError:
            response_data = response.text

        # Return success response
        return {
            "status": "success",
            "content": [{
                "text": f"Request successful!\n\nURL: {response.url}\nStatus: {response.status_code}\n\nResponse:\n{json.dumps(response_data, indent=2) if isinstance(response_data, (dict, list)) else response_data}"
            }],
            "response_code": response.status_code,
            "response_headers": dict(response.headers),
            "data": response_data
        }

    except requests.exceptions.RequestException as e:
        # Handle request errors
        return {
            "status": "error",
            "content": [{
                "text": f"Request failed: {str(e)}"
            }]
        }

    except Exception as e:
        # Handle any other errors
        return {
            "status": "error",
            "content": [{
                "text": f"Unexpected error: {str(e)}"
            }]
        }

# Example usage:
if __name__ == "__main__":
    # Simple GET request
    result = fetch_data("https://jsonplaceholder.typicode.com/posts/1")
    print(result)

    # GET with parameters
    result = fetch_data(
        url="https://jsonplaceholder.typicode.com/posts",
        params={"userId": 1}
    )
    print(result)

    # POST request with data
    result = fetch_data(
        url="https://jsonplaceholder.typicode.com/posts",
        method="POST",
        data={
            "title": "Test Post",
            "body": "This is a test post",
            "userId": 1
        }
    )
    print(result)
```
