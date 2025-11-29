from .xml_io  import load_xml,  save_xml    # noqa
from .json_io import load_json, save_json   # noqa
from .yaml_io import load_yaml, save_yaml   # noqa
from .csv_io  import load_csv,  save_csv    # noqa

"""
DOCUMENTATION API IO.

Principe
--------
Pour chaque format, deux fonctions sont exposées :

    - load_<format>(path: str) -> list[dict]
    
        Charge un fichier <format> et en retourne une liste de
         dictionnaires nettoyé ("1" -> int 1, 1.5, -> float 1.5,
         "True;true,False;false" -> bool True,False, else -> str)


    - save__<format>(data: list[dict], path: str, filename: str) -> <format>
    
        Prend en parametre une liste de dictionnaires (date), un endroit 
        où deposer le ficher (path) et un nom pour le fichier (filename)
        et creer le fichier dans le format <format>

Formats supportés
-----------------
- csv
- json
- xml
- yaml

Implementation
--------------
    import data_io.api_io as api
    
    data_in  = api.load_<format>(path: str)
    data_out = api.save_<format>(data: list[dict], path: str, filename: str)
    
"""