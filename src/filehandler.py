import json

def get_file_path(type):
    match type:
        case "clan":
            return "resources/clanData/clan_data.json"
        case "member":
            return "resources/clanData/member_data.json"
        case "season":
            return "resources/clanData/season_data.json"
        case "old_member":
            return "resources/clanData/old_member_data.json"
        case _:
            return None


def read_from_file(type):
    FILE_PATH = get_file_path(type)
    
    try:
        with open(FILE_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        return {"error": "File not found"}
    except json.JSONDecodeError:
        return {"error": "Error decoding JSON"}


def write_to_file(type, data):
    FILE_PATH = get_file_path(type)

    try:
        with open(FILE_PATH, "w", encoding='utf-8') as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        return {"error": str(e)}