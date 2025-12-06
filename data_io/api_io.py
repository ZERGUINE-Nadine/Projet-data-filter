# IO
from data_io.io.xml_io  import load_xml,  save_xml  # noqa
from data_io.io.json_io import load_json, save_json # noqa
from data_io.io.yaml_io import load_yaml, save_yaml # noqa
from data_io.io.csv_io  import load_csv,  save_csv  # noqa
# Filter & Sort
from data_io.mp.data_sort   import *                # noqa
from data_io.mp.data_filter import *                # noqa
from data_io.mp.data_stats  import *                # noqa

"""
DOCUMENTATION API IO.

Principe
--------
Pour chaque format, deux fonctions sont exposées :

    - load_<format>(path: str) -> list[dict]
    
        Charge un fichier <format> et en retourne une liste de
         dictionnaires nettoyé ("1" -> int 1, 1.5, -> float 1.5,
         "True;true,False;false" -> bool True,False, else -> str)


    - save_<format>(data: list[dict], path: str) -> <format>
    
        Prend en parametre une liste de dictionnaires (date), un endroit 
        où deposer le ficher (path) et creer le fichier dans le format <format>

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
    data_out = api.save_<format>(data: list[dict], path: str,)
    
"""