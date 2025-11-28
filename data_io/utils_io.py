"""
    Fonctions utilitaires
"""

def convert_to_type(str_type:str):
    """
    Convertisseur d'un type str vers son type
    - str_type : str quelconque a return dans son type
    """
    # None ?
    if str_type is None: return None
    # int ?
    try: return int(str_type)
    except ValueError: pass
    # float ?
    try: return float(str_type)
    except ValueError: pass
    # Bool ?
    if str_type.lower() == "true": return True
    if str_type.lower() == "false": return False
    # sinon str
    return str_type

def convert_to_str(value_type)->str:
    """
    Convertisseur d'un type vers du str
    - value_type : type quelconque à return en str
    """
    if isinstance(value_type, bool):
        return "true" if value_type else "false"
    return str(value_type)