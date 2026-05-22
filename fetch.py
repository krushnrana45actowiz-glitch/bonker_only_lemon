# Performs Request related operationsimport requests
from curl_cffi import requests
import threading
from config import *



def make_requests(method, url):
    response = requests.request(
        method=method, 
        url=url, 
        headers=DEFAULT_HEADERS,
        impersonate="chrome120"
    )
    if response.status_code == 200:
      
        return {
            "status": response.status_code,
            "is_success": True,
            "body": response.content,
            "error": None
        }
        
    else:
        return {
                "status": response.status_code,
                "is_success": False,
                "body": response.content,
                "error": "SOMETHING_WENT_WRONG"
            }

