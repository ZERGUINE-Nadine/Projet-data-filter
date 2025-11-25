import yaml
import utils_io
import path
import xml_io


def load_file_yaml(path: str) -> list[dict]:
    with open(path, 'r') as file:
        data = yaml.safe_load(file)

        child_list_dico = []

        for key, value in data.items():
            """
                Recup la root :
                - Soit C'est directement une liste -> on a la root
                - Soit C'est un dict qui contient une list (super
                  marrant le yaml, tu peux avoir plusieur "ficher"
                  dans un seul fichier
            """
            # list
            if isinstance(value, list):
                root = value
            # dict
            if isinstance(value, dict):
                for s_key, s_value in value.items():
                    if isinstance(s_value, list):
                        root = s_value


                for child in root:
                    child_dico = {}

                    for child_key, child_value in child.items():
                        # si value est un dic -> contient des sous el
                        if isinstance(child_value, dict):
                            for sub_key, sub_value in child_value.items():
                                if isinstance(sub_value, list):
                                    child_dico[child_key] = [utils_io.convert_to_type(sub_sub_value) for sub_sub_value in sub_value]
                                else:
                                    child_dico[child_key] = utils_io.convert_to_type(sub_value)

                        # Sinon on fait juste le clean du type de la value
                        else:
                            child_dico[child_key] = utils_io.convert_to_type(child_value)

                    child_list_dico.append(child_dico)

    return child_list_dico
    #print(child_list_dico)

# -------------------------------------------------------------- #
"""
    Zone de test
"""

def load_file_yaml_test(path: str) -> list[dict]:
    with open(path, 'r') as file:
        data = yaml.safe_load(file)
    print(data)
""" Yaml -> list[dic] -> Xml """
xml_io.save_list_dict_to_xml(load_file_yaml(path.path_yaml), path.file_path_xml, "Student_yaml_py_xml")
#load_file_yaml_test(path.path_yaml)
