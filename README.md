# Open WhatsApp AI Agent
Early-stage WhatsApp Cloud API assistant scaffold for small businesses. Currently uses rule-based reply suggestions, not an LLM. Incoming webhook processing is dry-run only; no automatic messages are sent. Future work: AI provider integration, durable message deduplication, human approval queue, CRM and quotation integration.

## Setup
Python 3.10+, `pip install -r requirements.txt`. Set VERIFY_TOKEN and META_APP_SECRET as environment variables. Run `flask --app app run` locally. For Meta webhook verification, deploy behind HTTPS using a production WSGI server. Configure `/webhook` as the callback. For explicit operator sends using `send_reply`, configure GRAPH_API_VERSION (a supported Meta version), PHONE_NUMBER_ID and WHATSAPP_TOKEN. Use a Meta test number first. Never commit credentials. Only contact consenting recipients; use approved templates outside the permitted customer service window. No guarantee against account restrictions.

## Tests
`python -m unittest test_app`.

## Limitations
No live Meta or LLM testing, persistent storage, production queue or deployment included. The webhook currently discards suggested replies; it is a scaffold, not a deployed chatbot. No business data included.
