import requests

# رابط تشغيل نموذج LTX-2.3-22b-IC-LoRA-LipDub لتركيب الصوت وحركة الشفاه
API_URL = "https://api-inference.huggingface.co/models/Lightricks/LTX-2.3-22b-IC-LoRA-LipDub"
HEADERS = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}

def query_lipdub(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.content

print("برنامج تشغيل LTX-2.3-22b-IC-LoRA-LipDub جاهز!")
