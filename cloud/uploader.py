import requests

def upload_frame(frame_path, url="https://httpbin.org/post"):
    files = {'file': open(frame_path, 'rb')}
    response = requests.post(url, files=files)
    return response.status_code
