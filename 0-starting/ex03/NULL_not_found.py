import math

def NULL_not_found(object: any) -> int:
    obj_type = type(object)
    
    if object is None:
        print(f"Nothing: {object} {obj_type}")
        return 0
    elif isinstance(object, float) and math.isnan(object):
        print(f"Cheese: {object} {obj_type}")
        return 0
    elif object == 0 and type(object) == int:
        print(f"Zero: {object} {obj_type}")
        return 0
    elif object == "" and type(object) == str:
        print(f"Empty: {obj_type}")
        return 0
    elif object is False and type(object) == bool:
        print(f"Fake: {object} {obj_type}")
        return 0
    else:
        print("Type not Found")
        return 1
