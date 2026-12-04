"""Построение XML-представления вычисленных констант."""

from xml.etree import ElementTree as ET


class XmlBuilder:
    """Преобразует словарь констант в XML-дерево."""

    def build(self, constants):
        """Возвращает корневой элемент <config>."""
        root = ET.Element('config')
        for name, value in constants.items():
            child = ET.SubElement(root, 'constant', name=name)
            self._append_value(child, value)
        return root

    def _append_value(self, parent, value):
        """Рекурсивно добавляет значение в XML-узел."""
        if isinstance(value, dict):
            self._append_dict(parent, value)
        elif isinstance(value, list):
            self._append_list(parent, value)
        elif isinstance(value, str):
            node = ET.SubElement(parent, 'string')
            node.text = value
        else:
            node = ET.SubElement(parent, 'number')
            node.text = repr(value)

    def _append_dict(self, parent, value):
        """Добавляет словарь как <dict>."""
        dict_node = ET.SubElement(parent, 'dict')
        for key, item in value.items():
            entry = ET.SubElement(dict_node, 'entry', key=key)
            self._append_value(entry, item)

    def _append_list(self, parent, value):
        """Добавляет массив как <array>."""
        array_node = ET.SubElement(parent, 'array')
        for item in value:
            self._append_value(array_node, item)

    def to_string(self, root):
        """Сериализует дерево в строку с отступами."""
        ET.indent(root, space='  ')
        return ET.tostring(root, encoding='unicode')
