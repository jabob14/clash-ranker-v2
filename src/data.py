import coc

from config import *
from filehandler import read_from_file, write_to_file
from utils import get_time, get_cwl_date, get_clan_games_date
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



# Format member data correctly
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


# Format clan data into dictionary
def create_clan_data(clan):

    time = get_time()

    clan_data = {
        "lastUpdated": time,
        "clanInfo": {
            "clanTag": clan.tag,
            "clanName": clan.name,
            "clanBadge": clan.badge.url,
            "clanLevel": clan.level,
            "clanType": clan.type,
            "clanDescription": clan.description,
            "clanLocation": clan.location.name if clan.location else "Unknown",
            "clanPoints": clan.points,
            "clanBuilderBasePoints": clan.builder_base_points,
            "clanCapitalPoints": clan.capital_points,
            "clanRequiedTownhall": clan.required_townhall,
            "clanWarFrequency": clan.war_frequency,
            "clanWarStreak": clan.war_win_streak,
            "clanWarWins": clan.war_wins,
            "clanWarTies": clan.war_ties,
            "clanWarLosses": clan.war_losses,
            "clanWarTotal": clan.war_wins + clan.war_ties + clan.war_losses,
            "clanMemberCount": clan.member_count,
            "clanWarLeague": clan.war_league.name if clan.war_league else "",
            "clanCapitalLeague": clan.capital_league.name if clan.capital_league else "",
            "clanSharelink": clan.share_link
        },
        "topMembers": {
        },
        "countDown": {
            "cwl": get_cwl_date(),
            "clanGames": get_clan_games_date()
        }
    }

    return clan_data


# Sort members by total score
def sort_members_by_score(members):
    return sorted(members, key=lambda m: m.current_stats["totalScore"], reverse=True)


def get_top_members(clan, members):
    
    def awards_score(member):
        return (member.awards["1st"] * FIRST_PLACE_AWARD_MULTIPLIER + 
                member.awards["2nd"] * SECOND_PLACE_AWARD_MULTIPLIER + 
                member.awards["3rd"] * THIRD_PLACE_AWARD_MULTIPLIER)
    
    sorted_members = sorted(members, key=awards_score, reverse=True)
    
    top_3 = sorted_members[:3]
    
    clan["topMembers"] = {
        f"top{i + 1}": {
            "name": member.name,
            "awards": member.awards,
        }
        for i, member in enumerate(top_3)
    }
    
    return clan
    


async def fetch_clan_data(COC_EMAIL, COC_PASSWORD, CLAN_TAG):
    async with coc.Client() as client:
        
        await client.login(COC_EMAIL, COC_PASSWORD)

        if not coc.utils.is_valid_tag(CLAN_TAG):
            print(f"Error: '{CLAN_TAG}' is not a valid clan tag.")
            return
        
        try:
            clan = await client.get_clan(CLAN_TAG)
            
            clan_data = create_clan_data(clan)
        
            member_data = create_member_data(clan.members)

            clan_data = get_top_members(clan_data, member_data)

            return clan_data, member_data
        
        except coc.NotFound:
            print(f"Clan with tag {CLAN_TAG} was not found.")
        except coc.Maintenance:
            print("The Clash of Clans API is currently in a maintenance break.")
        except Exception as e:
            print(f"An unexpected error occurred while fetching clan data: {e}")
        return []