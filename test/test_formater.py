import json
import unittest
import xml.etree.ElementTree as ET
from hello_world.formater import (
    PLAIN,
    PLAIN_LO,
    PLAIN_UP,
    JSON,
    XML,
    format_to_json,
    format_to_xml,
    get_formatted,
    plain_text,
    plain_text_lower_case,
    plain_text_upper_case,
)


class TestFormater(unittest.TestCase):
    def test_plain_text(self):
        self.assertEqual("Jan Witaj", plain_text("Witaj", "Jan"))

    def test_plain_uppercase(self):
        self.assertEqual(
            "EEEMSG WWWW",
            plain_text_upper_case("wwww", "eeemsg")
        )

    def test_plain_lowercase(self):
        self.assertEqual(
            "eeemsg wwww",
            plain_text_lower_case("WWWW", "EEEMSG")
        )

    def test_format_to_json(self):
        raw = format_to_json("Witaj", "Jan")
        self.assertEqual({"imie": "Jan", "msg": "Witaj"}, json.loads(raw))

    def test_format_to_xml(self):
        raw = format_to_xml("Witaj", "Jan")
        root = ET.fromstring(raw)
        self.assertEqual("greetings", root.tag)
        self.assertEqual("Jan", root.find("name").text)
        self.assertEqual("Witaj", root.find("msg").text)

    def test_get_formatted(self):
        self.assertEqual("Jan Witaj", get_formatted("Witaj", "Jan", PLAIN))
        self.assertEqual(
            "JAN WITAJ",
            get_formatted("Witaj", "Jan", PLAIN_UP)
        )
        self.assertEqual(
            "jan witaj",
            get_formatted("Witaj", "Jan", PLAIN_LO)
        )
        self.assertEqual(
            {"imie": "Jan", "msg": "Witaj"},
            json.loads(get_formatted("Witaj", "Jan", JSON))
        )
        xml_root = ET.fromstring(get_formatted("Witaj", "Jan", XML))
        self.assertEqual("Jan", xml_root.find("name").text)
        self.assertEqual("", get_formatted("Witaj", "Jan", "unknown"))
