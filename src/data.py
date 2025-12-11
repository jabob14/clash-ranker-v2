import coc

from filehandler import read_from_file, write_to_file
from utils import get_time
from member import Member


def load_old_member_data():
    member_data = read_from_file("old_member")
    if "error" in member_data:
        return {}
    return member_data

def get_old_members():
    member_data = read_from_file("member")
    if "error" in member_data:
        return {}
    return member_data


def create_member_data(members):
    current_members = read_from_file("member")

    member_list = []
    for member in members:
        member_obj = Member(member, current_members)
        member_list.append(member_obj)
    
    return member_list


# Sort members by total score
def sort_members_by_score(members):
    return sorted(members, key=lambda m: m.current_stats["totalScore"], reverse=True)

 
# Format clan data into dictionary
def create_clan_data(clan):
    time = get_time()

    clan_data = {
        "lastUpdated": time,
        "clanInfo": {
            "clanName": clan.name,
            "clanTag": clan.tag,
            "clanBadge": clan.badge.url,
            "clanLevel": clan.level,
            "clanDescription": clan.description,
            "clanMembers": clan.member_count,
            "warLeague": clan.war_league.name if clan.war_league else "",
            "capitalLeague": clan.capital_league.name if clan.capital_league else ""
        }
    }
    return clan_data


async def fetch_clan_data(COC_EMAIL, COC_PASSWORD, CLAN_TAG):
    async with coc.Client() as client:
        
        await client.login(COC_EMAIL, COC_PASSWORD)

        if not coc.utils.is_valid_tag(CLAN_TAG):
            print(f"Error: '{CLAN_TAG}' is not a valid clan tag.")
            return
        
        try:
            clan = await client.get_clan(CLAN_TAG)
            
            #create_clan_data(clan)
            return create_member_data(clan.members)
        
        except coc.NotFound:
            print(f"Clan with tag {CLAN_TAG} was not found.")
        except coc.Maintenance:
            print("The Clash of Clans API is currently in a maintenance break.")
        except Exception as e:
            print(f"An unexpected error occurred while fetching clan data: {e}")
        return []