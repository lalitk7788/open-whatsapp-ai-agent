import unittest
from unittest.mock import patch
from app import app, reply_for
class Tests(unittest.TestCase):
    def test_quote(self): self.assertIn('quantity',reply_for('price'))
    def test_default(self): self.assertIn('requirements',reply_for('hello'))
    def test_verify(self):
        with patch.dict('os.environ',{'VERIFY_TOKEN':'test'}):
            self.assertEqual(app.test_client().get('/webhook?hub.mode=subscribe&hub.verify_token=test&hub.challenge=123').data,b'123')
    def test_bad_signature(self):
        with patch.dict('os.environ',{'META_APP_SECRET':'test'}):
            self.assertEqual(app.test_client().post('/webhook',json={}).status_code,403)
