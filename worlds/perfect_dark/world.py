from collections.abc import Mapping
from typing import Any

from Options import Accessibility
from worlds.AutoWorld import World

from . import items, locations, regions, rules, web_world
from . import options as pd_options

from .options import (
    Goal,
    SkedarRuinsRequirements,
    MissionUnlockItem,
    ChallengeLogic,
)

class PerfectDarkWorld(World):
    game = "Perfect Dark"

    web = web_world.PerfectDarkWebWorld()

    options_dataclass = pd_options.PerfectDarkOptions
    options: pd_options.PerfectDarkOptions

    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    origin_region_name = "Carrington Institute"

    def generate_early(self) -> None:
        # Give a difficulty if none is selected
        if not self.options.difficulties:
            self.options.difficulties.value = frozenset({"Special Agent"})

        # Set mission stars to the max you can complete
        if (self.options.goal.value == Goal.option_complete_skedar_ruins 
                and (self.options.skedar_ruins_requirements.value == SkedarRuinsRequirements.option_complete_missions
                or self.options.skedar_ruins_requirements.value == SkedarRuinsRequirements.option_complete_both)):
            # Check how many missions are available
            num_of_difficulties = len(self.options.difficulties.value)
            total_missions = 20 * num_of_difficulties

            if self.options.required_mission_stars.value > total_missions:
                self.options.required_mission_stars.value = total_missions

        # Turn on challenges if the goal is to complete them
        if (self.options.goal.value == Goal.option_complete_skedar_ruins 
                and (self.options.skedar_ruins_requirements.value == SkedarRuinsRequirements.option_complete_challenges
                or self.options.skedar_ruins_requirements.value == SkedarRuinsRequirements.option_complete_both)):
            self.options.challenges.value = True

        # Turn on weapon training if you have weapon cheats enabled
        if self.options.weapon_cheats and not self.options.weapon_training:
            self.options.weapon_training.value = True

        # Turn on some options when playing alone
        if self.multiworld.players == 1:
            self.options.starting_items.value = True
            self.options.holotraining.value = True

            if not self.options.weapon_training and not self.options.pickupsanity and not self.options.glassanity:
                if (not self.options.challenges
                        or (self.options.challenges and self.options.challenge_logic.value == ChallengeLogic.option_strict)):
                    self.options.weapon_training.value = True

            if (self.options.goal.value == Goal.option_cheese_hunt
                    and self.options.accessibility.value == Accessibility.option_minimal
                    and not self.options.weapon_training):
                self.options.weapon_training.value = True

            if (self.options.mission_unlock_item.value == MissionUnlockItem.option_enabled_per_difficulty
                    and self.options.npcs
                    and len(self.options.difficulties.value) < 3
                    and not self.options.weapon_training):
                self.options.weapon_training.value = True

        # Set trap chance to 0 if every trap is excluded
        if len(self.options.excluded_traps.value) >= 10:
            self.options.trap_chance.value = 0

        if hasattr(self.multiworld, "re_gen_passthrough"):
            if "Perfect Dark" in self.multiworld.re_gen_passthrough:
                passthrough = self.multiworld.re_gen_passthrough["Perfect Dark"]

                # Sync options for weighted values
                self.options.goal.value = passthrough["goal"]
                self.options.skedar_ruins_requirements.value = passthrough["skedar_ruins_requirements"]
                self.options.cheese_total.value = passthrough["cheese_total"]
                self.options.required_cheese_percentage.value = passthrough["required_cheese_percentage"]
                self.options.mission_logic.value = passthrough["mission_logic"]
                self.options.difficulties.value = passthrough["difficulties"]
                self.options.required_mission_stars.value = passthrough["required_mission_stars"]
                self.options.mission_unlock_item.value = passthrough["mission_unlock_item"]
                self.options.weapon_progression.value = passthrough["weapon_progression"]
                self.options.challenges.value = passthrough["challenges"]
                self.options.required_challenge_stars.value = passthrough["required_challenge_stars"]
                self.options.challenge_logic.value = passthrough["challenge_logic"]
                self.options.challenge_unlock_item.value = passthrough["challenge_unlock_item"]
                self.options.weapon_training.value = passthrough["weapon_training"]
                self.options.device_training.value = passthrough["device_training"]
                self.options.holotraining.value = passthrough["holotraining"]
                self.options.completion_cheats.value = passthrough["completion_cheats"]
                self.options.timed_cheats.value = passthrough["timed_cheats"]
                self.options.weapon_cheats.value = passthrough["weapon_cheats"]
                self.options.npcs.value = passthrough["npcs"]
                self.options.alternate_exits.value = passthrough["alternate_exits"]
                self.options.pickupsanity.value = passthrough["pickupsanity"]
                self.options.glassanity.value = passthrough["glassanity"]
                self.options.random_enemy_weapons.value = passthrough["random_enemy_weapons"]

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.PerfectDarkItem:
        return items.create_item_with_correct_classification(self, name)

    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> dict[str, Any]:
        percent = float(self.options.required_cheese_percentage.value) / 100
        required_cheese = int(round(self.options.cheese_total.value * percent, 0))

        if required_cheese == 0:
            required_cheese = 1

        slot_data: dict[str, Any] = {
            "goal": self.options.goal.value,
            "skedar_ruins_requirements": self.options.skedar_ruins_requirements.value,
            "required_cheese": required_cheese,
            "cheese_total": self.options.cheese_total.value,
            "required_cheese_percentage": self.options.required_cheese_percentage.value,
            "mission_logic": self.options.mission_logic.value,
            "difficulties": self.options.difficulties.value,
            "required_mission_stars": self.options.required_mission_stars.value,
            "mission_unlock_item": self.options.mission_unlock_item.value,
            "weapon_progression": self.options.weapon_progression.value,
            "prog_weapons_in_challenges": self.options.prog_weapons_in_challenges.value,
            "master_key": self.options.master_key.value,
            "challenges": self.options.challenges.value,
            "required_challenge_stars": self.options.required_challenge_stars.value,
            "challenge_logic": self.options.challenge_logic.value,
            "challenge_unlock_item": self.options.challenge_unlock_item.value,
            "shorter_challenges": self.options.shorter_challenges.value,
            "weapon_training": self.options.weapon_training.value,
            "device_training": self.options.device_training.value,
            "holotraining": self.options.holotraining.value,
            "completion_cheats": self.options.completion_cheats.value,
            "timed_cheats": self.options.timed_cheats.value,
            "weapon_cheats": self.options.weapon_cheats.value,
            "include_cheats_in_pool": self.options.include_cheats_in_item_pool.value,
            "npcs": self.options.npcs.value,
            "alternate_exits": self.options.alternate_exits.value,
            "pickupsanity": self.options.pickupsanity.value,
            "glassanity": self.options.glassanity.value,
            "random_music": self.options.random_music.value,
            "random_heads": self.options.random_heads.value,
            "random_bodies": self.options.random_bodies.value,
            "random_enemy_weapons": self.options.random_enemy_weapons.value,
            "random_buddy_weapons": self.options.random_buddy_weapons.value,
            "random_challenge_stages": self.options.random_challenge_stages.value,
            "disable_blur": self.options.disable_blur.value,
            "deathlink": self.options.deathlink.value,
        }

        return slot_data

    @staticmethod
    def interpret_slot_data(slot_data: dict[str, Any]) -> dict[str, Any]:
        return slot_data
