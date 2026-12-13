import unittest
from hello_world import app


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()

    def test_msg(self):
        rv = self.app.get('/')
        self.assertEqual(b'Emanuel Hello World v2 - CD dziala!', rv.data)

    def test_msg_with_output(self):
        rv = self.app.get('/?output=json')
        expected = (
            b'{ "imie":"Emanuel", "msg":"Hello World v2 - CD dziala!"}'
        )
        self.assertEqual(expected, rv.data)

    def test_msg_with_xml_output(self):
        rv = self.app.get('/?output=xml')
        expected = (
            b'<greetings>\n'
            b'  <name>Emanuel</name>\n'
            b'  <msg>Hello World v2 - CD dziala!</msg>\n'
            b'</greetings>'
        )
        self.assertEqual(expected, rv.data)

    def test_msg_with_custom_name(self):
        rv = self.app.get('/?name=apolonia&output=json')
        expected = (
            b'{ "imie":"apolonia", "msg":"Hello World v2 - CD dziala!"}'
        )
        self.assertEqual(expected, rv.data)
