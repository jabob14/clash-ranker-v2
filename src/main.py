
import asyncio
import os
from dotenv import load_dotenv

from data import fetch_clan_data, create_member_data, sort_members_by_score, create_clan_data
from filehandler import write_to_file

def main_menu(COC_EMAIL, COC_PASSWORD, CLAN_TAG):

    print("Main running...")



    
    clan_data, member_data = asyncio.run(fetch_clan_data(COC_EMAIL, COC_PASSWORD, CLAN_TAG))

    member_data = sort_members_by_score(member_data)

    member_list = {}

    for member in member_data:
        member_list[member.tag] = member.to_json()

    write_to_file("member", member_list)
    write_to_file("clan", clan_data)


def archive_season_data(members, season_label):
    members = sort_members_by_score(members)
    index = 1
    for member in members:
        if index < 4:
            member.add_award(index)
        index += 1
        member.archive_current_stats(season_label)


    


if __name__ == "__main__":

    load_dotenv()

    # Load environment variables
    COC_EMAIL = os.getenv("COC_EMAIL")
    COC_PASSWORD = os.getenv("COC_PASSWORD")
    CLAN_TAG = os.getenv("CLAN_TAG")

    if not COC_EMAIL or not COC_PASSWORD or not CLAN_TAG:
        raise ValueError("COC_EMAIL, COC_PASSWORD, and CLAN_TAG must be set in environment variables")
    
    # Start the main menu
    main_menu(COC_EMAIL, COC_PASSWORD, CLAN_TAG)
    