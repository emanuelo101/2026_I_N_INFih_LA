import json
import unittest
import xml.etree.ElementTree as ET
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
        data = json.loads(rv.data)
        self.assertEqual(
            {"imie": "Emanuel", "msg": "Hello World v2 - CD dziala!"},
            data
        )

    def test_msg_with_xml_output(self):
        rv = self.app.get('/?output=xml')
        root = ET.fromstring(rv.data)
        self.assertEqual("greetings", root.tag)
        self.assertEqual("Emanuel", root.find("name").text)
        self.assertEqual(
            "Hello World v2 - CD dziala!",
            root.find("msg").text
        )

    def test_msg_with_custom_name(self):
        rv = self.app.get('/?name=apolonia&output=json')
        data = json.loads(rv.data)
        self.assertEqual(
            {"imie": "apolonia", "msg": "Hello World v2 - CD dziala!"},
            data
        )
