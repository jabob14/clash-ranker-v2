from utils import get_time
from config import CLAN_GAMES_REWARD, MAXED_CLAN_GAMES_BONUS, CAPITAL_RAID_REWARD, CWL_STAR_REWARD, TOP_DONATOR_BONUS, MISSED_ATTACK_PENALTY

class Member:
    def __init__(self, member_info, current_members):
        self.name = member_info.name
        self.tag = member_info.tag
        self.townhall = member_info.town_hall
        self.level = member_info.exp_level
        self.trophies = member_info.trophies
        self.role = member_info.role

        if member_info.tag in current_members:
            self.total_donations = current_members[member_info.tag]["total_donations"]
            self.missed_attacks = current_members[member_info.tag]["missed_attacks"]
            self.date_joined = current_members[member_info.tag]["date_joined"]
            self.all_time_score = current_members[member_info.tag]["all_time_score"]

            # Load awards for historical seasons
            self.awards = {
                "1st" : current_members[member_info.tag]["awards"]["1st"],
                "2nd" : current_members[member_info.tag]["awards"]["2nd"],
                "3rd" : current_members[member_info.tag]["awards"]["3rd"]
            }

            if member_info.donations < current_members[member_info.tag]["current_stats"]["donations"]:
                self.total_donations += current_members[member_info.tag]["current_stats"]["donations"]
            
            # Current season statistics
            self.current_stats = {
                "donations":            member_info.donations,
                "bonusScore":           current_members[member_info.tag]["current_stats"]["bonusScore"],
                "clanGamesScore":       current_members[member_info.tag]["current_stats"]["clanGamesScore"],
                "clanWarLeagueStars":   current_members[member_info.tag]["current_stats"]["clanWarLeagueStars"],
                "capitalAttacks":       current_members[member_info.tag]["current_stats"]["capitalAttacks"],
                "capitalAttacksWeek1":  current_members[member_info.tag]["current_stats"]["capitalAttacksWeek1"],
                "capitalAttacksWeek2":  current_members[member_info.tag]["current_stats"]["capitalAttacksWeek2"],
                "capitalAttacksWeek3":  current_members[member_info.tag]["current_stats"]["capitalAttacksWeek3"],
                "capitalAttacksWeek4":  current_members[member_info.tag]["current_stats"]["capitalAttacksWeek4"],
                "capitalAttacksWeek5":  current_members[member_info.tag]["current_stats"]["capitalAttacksWeek5"],
                "missedAttacksSeason":  current_members[member_info.tag]["current_stats"]["missedAttacksSeason"],
                "totalScore":           current_members[member_info.tag]["current_stats"]["totalScore"]
            }

            self.history = current_members[member_info.tag]["history"]

        else:
            self.missed_attacks = 0
            self.date_joined = get_time()
            self.total_donations = member_info.donations
            self.all_time_score = 0

            # Initialize awards for historical seasons
            self.awards = {
                "1st" : 0,
                "2nd" : 0,
                "3rd" : 0
            }

            # Reset current season statistics
            self.current_stats = {
                "donations": member_info.donations,
                "bonusScore": 0,
                "clanGamesScore": 0,
                "clanWarLeagueStars": 0,
                "capitalAttacks": 0,
                "capitalAttacksWeek1": 0,
                "capitalAttacksWeek2": 0,
                "capitalAttacksWeek3": 0,
                "capitalAttacksWeek4": 0,
                "capitalAttacksWeek5": 0,
                "missedAttacksSeason": 0,
                "totalScore": 0
            }

            # Storage for historical data
            self.history = {}


    
    def __repr__(self):
        return f"Member(name={self.name!r}, tag={self.tag!r}, townhall={self.townhall}, level={self.level}, trophies={self.trophies})"

    def archive_current_stats(self, season_label):
        self.history[season_label] = self.current_stats

        self.current_stats = {
                "donations": 0,
                "bonusScore": 0,
                "clanGamesScore": 0,
                "clanWarLeagueStars": 0,
                "capitalAttacks": 0,
                "capitalAttacksWeek1": 0,
                "capitalAttacksWeek2": 0,
                "capitalAttacksWeek3": 0,
                "capitalAttacksWeek4": 0,
                "capitalAttacksWeek5": 0,
                "missedAttacksSeason": 0,
                "totalScore": 0
            }

       
    def calulate_score(self):
        total_score = 0

        # Clan Games Score
        clan_games_points = self.current_stats["clanGamesScore"]
        if clan_games_points >= 4000:
            clan_games_score = clan_games_points * CLAN_GAMES_REWARD + MAXED_CLAN_GAMES_BONUS
        else:
            clan_games_score = clan_games_points * CLAN_GAMES_REWARD

        # Capital Raid Score
        total_capital_attacks = (
            self.current_stats["capitalAttacksWeek1"] +
            self.current_stats["capitalAttacksWeek2"] +
            self.current_stats["capitalAttacksWeek3"] +
            self.current_stats["capitalAttacksWeek4"] +
            self.current_stats["capitalAttacksWeek5"]
        )
        capital_raid_score = total_capital_attacks * CAPITAL_RAID_REWARD
        
        # Clan War League Stars Score
        clan_war_league_stars = self.current_stats["clanWarLeagueStars"]
        cwl_score = clan_war_league_stars * CWL_STAR_REWARD

        # Bonus Score
        bonus_score = self.current_stats["bonusScore"]

        # Missed Attacks Penalty
        missed_attacks = self.current_stats["missedAttacksSeason"]
        missed_attacks_penalty = missed_attacks * MISSED_ATTACK_PENALTY

        # Add to total score
        total_score += clan_games_score + capital_raid_score + cwl_score + bonus_score + missed_attacks_penalty

        #Update scores
        self.current_stats["totalScore"] = total_score
        self.current_stats["totalCapitalAttacks"] = total_capital_attacks
        

    # Record a missed attack
    def missed_attack(self):
        self.missed_attacks += 1
        self.current_stats["missedAttacksSeason"] += 1


    # Add award based on position
    def add_award(self, position):
        if position == 1:
            self.awards["1st"] += 1
        elif position == 2:
            self.awards["2nd"] += 1
        elif position == 3:
            self.awards["3rd"] += 1


    def to_dict(self):
        return


    def to_json(self):
        return {
            "name": self.name,
            "tag": self.tag,
            "townhall": self.townhall,
            "level": self.level,
            "trophies": self.trophies,
            "role": str(self.role),
            "missed_attacks": self.missed_attacks,
            "date_joined": self.date_joined,
            "total_donations": self.total_donations,
            "all_time_score": self.all_time_score,
            "awards": self.awards,
            "current_stats": self.current_stats,
            "history": self.history
        }
        