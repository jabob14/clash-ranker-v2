import coc

from filehandler import read_from_file, write_to_file
from utils import get_time
from member import Member


def load_old_member_data():
    member_data = read_from_file("old_member")
    if "error" in member_data:
        return {}
    return member_data

def get_current_members():
    member_data = read_from_file("member")
    if "error" in member_data:
        return {}
    return member_data


def create_member_data(members):
    current_members = get_current_members()

    # Check for members that are in current_members but not in the new members list
    new_member_tags = {member.tag for member in members}
    missing_members = {}

    for current_member in current_members:
        if current_member not in new_member_tags:
            print("hitta")
            missing_members[current_member] = current_members[current_member]

    if missing_members:
        old_member_data = load_old_member_data()
        old_member_data.update(missing_members)
        write_to_file("old_member", old_member_data)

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