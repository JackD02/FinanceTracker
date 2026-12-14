import xml.etree.ElementTree as ET

""" Test script to check if the XML file is valid and can be loaded into the app """

try:
    ET.parse("Front_ui.ui")
    print("UI file XML is valid")

except ET.ParseError as e:
    print("XML error:", e)

except FileNotFoundError:
    print("UI file not found")