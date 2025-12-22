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
            member_path = current_members[member_info.tag]
            member_all_time_path = member_path["all_time_scores"]
            member_current_stats_path = member_path["current_stats"]

            self.missed_attacks = member_path["missed_attacks"]
            self.date_joined = member_path["date_joined"]

            self.all_time_scores = {
                "all_time_donations":           member_all_time_path["all_time_donations"],
                "all_time_score":               member_all_time_path["all_time_score"],
                "all_time_capital_attacks":     member_all_time_path["all_time_capital_attacks"],
                "all_time_clan_games_score":    member_all_time_path["all_time_clan_games_score"],
                "all_time_cwl_stars":           member_all_time_path["all_time_cwl_stars"]
            }

            # Load awards for historical seasons
            self.awards = {
                "1st" : member_path["awards"]["1st"],
                "2nd" : member_path["awards"]["2nd"],
                "3rd" : member_path["awards"]["3rd"]
            }
            
            # Current season statistics
            self.current_stats = {
                "donations":            member_info.donations,
                "bonusScore":           member_current_stats_path["bonusScore"],
                "clanGamesScore":       member_current_stats_path["clanGamesScore"],
                "clanWarLeagueStars":   member_current_stats_path["clanWarLeagueStars"],
                "capitalAttacks":       member_current_stats_path["capitalAttacks"],
                "capitalAttacksWeek1":  member_current_stats_path["capitalAttacksWeek1"],
                "capitalAttacksWeek2":  member_current_stats_path["capitalAttacksWeek2"],
                "capitalAttacksWeek3":  member_current_stats_path["capitalAttacksWeek3"],
                "capitalAttacksWeek4":  member_current_stats_path["capitalAttacksWeek4"],
                "capitalAttacksWeek5":  member_current_stats_path["capitalAttacksWeek5"],
                "missedAttacksSeason":  member_current_stats_path["missedAttacksSeason"],
                "totalScore":           member_current_stats_path["totalScore"]
            }

            self.history = member_path["history"]

        else:
            self.missed_attacks = 0
            self.date_joined = get_time()

            self.all_time_scores = {
                "all_time_donations":           0,
                "all_time_score":               0,
                "all_time_capital_attacks":     0,
                "all_time_clan_games_score":    0,
                "all_time_cwl_stars":           0   
            }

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

    
    # Calculate total score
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


    # Convert member data to dictionary to save as JSON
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
            "all_time_scores": self.all_time_scores,
            "awards": self.awards,
            "current_stats": self.current_stats,
            "history": self.history
        }
        