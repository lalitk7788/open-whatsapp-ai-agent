import os, hmac, hashlib, json
import requests
from flask import Flask, request, abort
app = Flask(__name__)

def reply_for(message):
    text = message.lower()
    if any(x in text for x in ('price','quote','quotation')):
        return 'Please share the product, quantity, dimensions and delivery city for a quotation.'
    return 'Thank you for your enquiry. Please share your product requirements. Our team will assist you.'

@app.get('/webhook')
def verify():
    token = os.environ.get('VERIFY_TOKEN')
    if token and request.args.get('hub.mode') == 'subscribe' and hmac.compare_digest(request.args.get('hub.verify_token',''),token):
        return request.args.get('hub.challenge','')
    abort(403)

@app.post('/webhook')
def receive():
    secret = os.environ.get('META_APP_SECRET')
    if not secret: abort(503)
    expected = 'sha256=' + hmac.new(secret.encode(),request.get_data(),hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected,request.headers.get('X-Hub-Signature-256','')): abort(403)
    for entry in request.get_json().get('entry',[]):
        for change in entry.get('changes',[]):
            for msg in change.get('value',{}).get('messages',[]):
                if msg.get('type') == 'text':
                    # Dry run: no automatic outgoing messages or personal data logging.
                    reply_for(msg['text']['body'])
    return '',200

def send_reply(recipient, text):
    # Explicit operator action only; use within the permitted customer service window.
    version = os.environ['GRAPH_API_VERSION']
    phone = os.environ['PHONE_NUMBER_ID']
    response = requests.post(f'https://graph.facebook.com/{version}/{phone}/messages',headers={'Authorization':'Bearer '+os.environ['WHATSAPP_TOKEN']},json={'messaging_product':'whatsapp','to':recipient,'type':'text','text':{'body':text}},timeout=20)
    response.raise_for_status()
    return response.json()
