import yaml
import utils_io
import path
import xml_io


def load_yaml(path: str) -> list[dict]:
    """
        Convertit un fichier yaml en list de dico (+clean up des type)
        - path : chemin du fichier yaml
    """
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

def save_list_dict_to_yaml(data:list[dict], path: str, filename: str):
    """
        Convertit une liste de dico en fichier yaml
        - data     : list de dictionnaires
        - path     : chemin où poser le fichier yaml
        - filename : Nom du fichier xml en sortie
    """
    full_path = path + filename + ".yaml"
    with open(full_path, "w", encoding="utf-8") as file:
        """
            - default_flow_style=False : mode "block" ou non (ca fait litterallement un block)
            - sort_keys=False          : sorted ou non
        """
        yaml.safe_dump(
            data,
            file,
            default_flow_style=False,
            sort_keys=False,
            allow_unicode=True,
        )


if __name__ == "__main__":
  values = load_yaml(path.path_yaml)
