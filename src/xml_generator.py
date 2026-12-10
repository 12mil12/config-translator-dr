"""Генерация XML из вычисленных значений."""
import xml.etree.ElementTree as ET


def build_xml_element(value, parent):
    """Рекурсивно добавляет элемент value в parent."""
    if isinstance(value, int):
        child = ET.SubElement(parent, "number")
        child.text = f"0o{value:o}"
    elif isinstance(value, str):
        child = ET.SubElement(parent, "name")
        child.text = value
    elif isinstance(value, list):
        array = ET.SubElement(parent, "array")
        for item in value:
            build_xml_element(item, array)
    elif isinstance(value, dict):
        dictionary = ET.SubElement(parent, "dict")
        for key, val in value.items():
            entry = ET.SubElement(dictionary, "entry")
            entry.set("name", key)
            build_xml_element(val, entry)


def to_xml(values):
    """Возвращает XML-строку с корневым элементом config."""
    root = ET.Element("config")
    for value in values:
        build_xml_element(value, root)
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="unicode")