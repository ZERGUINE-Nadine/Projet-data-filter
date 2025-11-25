import xml.etree.ElementTree as ET
import utils_io
import path

def load_file_xml(path:str)->list[dict]:
    """
    Transforme un fichier xml en liste de dico
    - path : chemin du fichier xml
    """
    tree = ET.parse(path)
    root = tree.getroot()
    #print("racine :", root.tag)

    child_list_dico = []

    for child in root:
        child_dico = {}
        for content in child:
            # Si 1 seul el dans content de child
            if len(content) == 0:
                child_dico[content.tag] = utils_io.convert_to_type(content.text)
            else:
                # Si plusieurs el dans content de child
                values = []
                for sub in content:
                    values.append(utils_io.convert_to_type(sub.text))
                child_dico[content.tag] = values

        child_list_dico.append(child_dico)

    #print(child_list_dico)
    return child_list_dico

def save_list_dict_to_xml(data: list[dict], path:str, filename:str):
    """
    - data           : list de dictionnaires
    - path           : chemin où poser le fichier xml
    - filename       : Nom du fichier xml en sortie
    - root_tag       : nom de la balise racine
    - child_tag      : nom des "enfant" de la racine (les colonnes (key du dico))
    - sub_child_tage : nom par default des sub-tab des "enfants"
    """

    root_tag = "root"
    child_tag = "items"
    sub_child_tage = "item"

    root = ET.Element(root_tag)

    for child_dico in data:
        child_elem = ET.SubElement(root, child_tag)

        for key, value in child_dico.items():
            # Si plusieurs el dans content de child
            if isinstance(value, list):
                list_elem = ET.SubElement(child_elem, key)
                # Manière sauvage de trouver les sous elements (regarde s'il y a un s (items → item)
                if key.endswith("s") and len(key) > 1:
                    # Enlève le s et pouf, ça donne le sous-tag
                    sub_tag = key[:-1]
                else:
                    # sinon sous-tag par default = "item"
                    sub_tag = sub_child_tage

                for sub_value in value:
                    sub_elem = ET.SubElement(list_elem, sub_tag)
                    sub_elem.text = utils_io.convert_to_str(sub_value)
            # Sinon, on donne les values (.texte) normalement
            else:
                field_elem = ET.SubElement(child_elem, key)
                field_elem.text = utils_io.convert_to_str(value)

    tree = ET.ElementTree(root)
    tree.write(path + filename + ".xml", encoding="utf-8", xml_declaration=True)

# -------------------------------------------------------------- #
"""
    Zone de test
"""
"""
#load_student_xml(path)
data = load_file_xml(path.path_xml)

save_list_dict_to_xml(
    data=data,
    path=path.output_file_path_xml,
    filename="data.xml"
)
"""

#print(convert_to_type("5"),    type(convert_to_type("5")))
#print(convert_to_type("-5"),   type(convert_to_type("-5")))
#print(convert_to_type("5.5"),  type(convert_to_type("5.5")))
#print(convert_to_type("-5.5"), type(convert_to_type("-5.5")))
#print(convert_to_type("AA"),   type(convert_to_type("AA")))
#print(                "5",     type("5"))