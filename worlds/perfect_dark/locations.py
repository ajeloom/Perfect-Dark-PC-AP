from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location, LocationProgressType

from . import items

if TYPE_CHECKING:
    from .world import PerfectDarkWorld

from .options import Goal, SkedarRuinsRequirements, MissionLogic, WeaponProgression, AlternateExits
from .rules import has_challenges

FIRING_RANGE_WEAPONS = [
    "Falcon 2",
    "Falcon 2 (Silencer)",
    "Falcon 2 (Scope)",
    "MagSec 4",
    "Mauler",
    "Phoenix",
    "DY357 Magnum",
    "DY357-LX",
    "CMP150",
    "Cyclone",
    "Callisto NTG",
    "RC-P120",
    "Laptop Gun",
    "Dragon",
    "K7 Avenger",
    "AR34",
    "SuperDragon",
    "Shotgun",
    "Reaper",
    "Sniper Rifle",
    "FarSight XR-20",
    "Devastator",
    "Rocket Launcher",
    "Slayer",
    "Combat Knife",
    "Crossbow",
    "Tranquilizer",
    "Laser",
    "Grenade",
    "Timed Mine",
    "Proximity Mine",
    "Remote Mine"
]

LOCATION_NAME_TO_ID = {
    "dD Defection (Agent): Gain entrance to laboratory": 1,
    "dD Investigation (Agent): Holograph radioactive isotope": 4,
	"dD Investigation (Agent): Locate Dr. Caroll": 5,
    "dD Extraction (Agent): Access foyer elevator": 7,
	"dD Extraction (Agent): Defeat Cassandra's bodyguards": 8,
	"dD Extraction (Agent): Rendezvous at helipad": 9,
    "Carrington Villa (Agent): Save the negotiator": 10,
	"Carrington Villa (Agent): Activate wind generator": 11,
	"Carrington Villa (Agent): Rescue Carrington": 12,
    "Chicago (Agent): Retrieve drop point equipment": 13,
	"Chicago (Agent): Create vehicular diversion": 14,
	"Chicago (Agent): Gain entry to G5 Building": 15,
    "G5 Building (Agent): Holograph meeting conspirators": 16,
	"G5 Building (Agent): Retrieve Dr. Caroll backup from safe": 17,
	"G5 Building (Agent): Exit building": 18,
    "A51 Infiltration (Agent): Shut down air intercept radar": 19,
	"A51 Infiltration (Agent): Gain access to hangar lift": 20,
	"A51 Infiltration (Agent): Make contact with CI spy": 21,
    "A51 Rescue (Agent): Obtain and use lab technician disguise": 22,
	"A51 Rescue (Agent): Gain access to autopsy lab": 23,
	"A51 Rescue (Agent): Rescue the crash Survivor": 24,
    "A51 Escape (Agent): Rendezvous with CI spy": 25,
	"A51 Escape (Agent): Locate secret hangar": 26,
	"A51 Escape (Agent): Escape from Area 51": 27,
    "Air Base (Agent): Obtain disguise and enter base": 28,
	"Air Base (Agent): Subvert security monitoring system": 29,
	"Air Base (Agent): Board Air Force One": 30,
    "Air Force One (Agent): Locate President": 31,
	"Air Force One (Agent): Get President to escape capsule": 32,
	"Air Force One (Agent): Detach UFO from Air Force One": 33,
    "Crash Site (Agent): Activate distress beacon": 34,
	"Crash Site (Agent): Retire Presidential clone": 35,
	"Crash Site (Agent): Locate and rescue President": 36,
    "Pelagic II (Agent): Disable primary power source": 37,
	"Pelagic II (Agent): Deactivate GPS and autopilot": 38,
	"Pelagic II (Agent): Rendezvous and escape with Elvis": 39,
    "Deep Sea (Agent): Reactivate teleportals": 40,
	"Deep Sea (Agent): Disable Cetan megaweapon": 41,
	"Deep Sea (Agent): Escape from Cetan ship": 42,
    "CI Defense (Agent): Release hostages": 43,
	"CI Defense (Agent): Retrieve experimental weapon": 44,
	"CI Defense (Agent): Deactivate bomb": 45,
    "Attack Ship (Agent): Disable shield system": 46,
	"Attack Ship (Agent): Access navigational systems": 47,
	"Attack Ship (Agent): Gain control of bridge": 48,
    "Skedar Ruins (Agent): Identify temple targets": 49,
	"Skedar Ruins (Agent): Activate bridge": 50,
	"Skedar Ruins (Agent): Assassinate Skedar leader": 51,
    "Mr. Blonde's Revenge (Agent): Locate and escort Cassandra to helipad": 52,
    "Maian SOS (Agent): Activate distress signal": 55,
    "WAR! (Agent): Kill Skedar King": 58,
    "The Duel (Agent): Defeat dataDyne guard": 61,
	"dD Defection (Special Agent): Disable internal security hub": 62,
	"dD Defection (Special Agent): Obtain keycode necklace": 63,
	"dD Defection (Special Agent): Disable external comms hub": 64,
	"dD Defection (Special Agent): Gain entrance to laboratory": 65,
    "dD Investigation (Special Agent): Holograph radioactive isotope": 66,
	"dD Investigation (Special Agent): Start security maintenance cycle": 67,
	"dD Investigation (Special Agent): Shut down experiments": 68,
	"dD Investigation (Special Agent): Locate Dr. Caroll": 69,
    "dD Extraction (Special Agent): Access foyer elevator": 70,
	"dD Extraction (Special Agent): Destroy dataDyne hovercopter": 71,
	"dD Extraction (Special Agent): Defeat Cassandra's bodyguards": 72,
	"dD Extraction (Special Agent): Rendezvous at helipad": 73,
    "Carrington Villa (Special Agent): Save the negotiator": 74,
	"Carrington Villa (Special Agent): Eliminate rooftop snipers": 75,
	"Carrington Villa (Special Agent): Activate wind generator": 76,
	"Carrington Villa (Special Agent): Rescue Carrington": 77,
    "Chicago (Special Agent): Retrieve drop point equipment": 78,
	"Chicago (Special Agent): Prepare escape point": 79,
	"Chicago (Special Agent): Create vehicular diversion": 80,
	"Chicago (Special Agent): Gain entry to G5 Building": 81,
    "G5 Building (Special Agent): Deactivate laser grid systems": 82,
	"G5 Building (Special Agent): Holograph meeting conspirators": 83,
	"G5 Building (Special Agent): Retrieve Dr. Caroll backup from safe": 84,
	"G5 Building (Special Agent): Exit building": 85,
    "A51 Infiltration (Special Agent): Shut down air intercept radar": 86,
	"A51 Infiltration (Special Agent): Plant comms device on antenna": 87,
	"A51 Infiltration (Special Agent): Gain access to hangar lift": 88,
	"A51 Infiltration (Special Agent): Make contact with CI spy": 89,
    "A51 Rescue (Special Agent): Locate conspiracy evidence": 90,
	"A51 Rescue (Special Agent): Obtain and use lab technician disguise": 91,
	"A51 Rescue (Special Agent): Gain access to autospy lab": 92,
	"A51 Rescue (Special Agent): Rescue the crash Survivor": 93,
    "A51 Escape (Special Agent): Rendezvous with CI spy": 94,
	"A51 Escape (Special Agent): Locate secret hangar": 95,
	"A51 Escape (Special Agent): Revive Maian Bodyguard": 96,
	"A51 Escape (Special Agent): Escape from Area 51": 97,
    "Air Base (Special Agent): Obtain disguise and enter base": 98,
	"Air Base (Special Agent): Check in equipment": 99,
	"Air Base (Special Agent): Subvert security monitoring system": 100,
	"Air Base (Special Agent): Board Air Force One": 101,
    "Air Force One (Special Agent): Locate and retrieve equipment": 102,
	"Air Force One (Special Agent): Locate President": 103,
	"Air Force One (Special Agent): Get President to escape capsule": 104,
	"Air Force One (Special Agent): Detach UFO from Air Force One": 105,
    "Crash Site (Special Agent): Retrieve Presidential medical scanner": 106,
	"Crash Site (Special Agent): Activate distress beacon": 107,
	"Crash Site (Special Agent): Retire Presidential clone": 108,
	"Crash Site (Special Agent): Locate and rescue President": 109,
    "Pelagic II (Special Agent): Disable primary power source": 110,
	"Pelagic II (Special Agent): Deactivate GPS and autopilot": 111,
	"Pelagic II (Special Agent): Activate Moon Pool lift": 112,
	"Pelagic II (Special Agent): Rendezvous and escape with Elvis": 113,
    "Deep Sea (Special Agent): Reactivate teleportals": 114,
	"Deep Sea (Special Agent): Disable Cetan megaweapon": 115,
	"Deep Sea (Special Agent): Secure control room": 116,
	"Deep Sea (Special Agent): Escape from Cetan ship": 117,
    "CI Defense (Special Agent): Reactivate automatic defenses": 118,
	"CI Defense (Special Agent): Release hostages": 119,
	"CI Defense (Special Agent): Retrieve experimental weapon": 120,
	"CI Defense (Special Agent): Deactivate bomb": 121,
    "Attack Ship (Special Agent): Disable shield system": 122,
	"Attack Ship (Special Agent): Access navigational systems": 123,
	"Attack Ship (Special Agent): Sabotage engine systems": 124,
	"Attack Ship (Special Agent): Gain control of bridge": 125,
    "Skedar Ruins (Special Agent): Identify temple targets": 126,
	"Skedar Ruins (Special Agent): Activate bridge": 127,
	"Skedar Ruins (Special Agent): Gain access to Inner Sanctum": 128,
	"Skedar Ruins (Special Agent): Assassinate Skedar leader": 129,
    "Mr. Blonde's Revenge (Special Agent): Plant explosive device in lab lift": 130,
	"Mr. Blonde's Revenge (Special Agent): Locate and escort Cassandra to helipad": 131,
    "Maian SOS (Special Agent): Sabotage enemy medical experiment": 134,
	"Maian SOS (Special Agent): Activate distress signal": 135,
    "WAR! (Special Agent): Kill Skedar King": 138,
	"WAR! (Special Agent): Kill Skedar King 2": 139,
    "The Duel (Special Agent): Defeat dataDyne guard": 142,
	"The Duel (Special Agent): Defeat Jonathan Dark": 143,
	"dD Defection (Perfect Agent): Disable internal security hub": 144,
	"dD Defection (Perfect Agent): Obtain keycode necklace": 145,
	"dD Defection (Perfect Agent): Download project files": 146,
	"dD Defection (Perfect Agent): Disable external comms hub": 147,
	"dD Defection (Perfect Agent): Gain entrance to laboratory": 148,
	"dD Investigation (Perfect Agent): Holograph radioactive isotope": 149,
	"dD Investigation (Perfect Agent): Start security maintenance cycle": 150,
	"dD Investigation (Perfect Agent): Shut down experiments": 151,
	"dD Investigation (Perfect Agent): Obtain experimental technologies": 152,
	"dD Investigation (Perfect Agent): Locate Dr. Caroll": 153,
	"dD Extraction (Perfect Agent): Access foyer elevator": 154,
	"dD Extraction (Perfect Agent): Reactivate office elevator": 155,
	"dD Extraction (Perfect Agent): Destroy dataDyne hovercopter": 156,
	"dD Extraction (Perfect Agent): Defeat Cassandra's bodyguards": 157,
	"dD Extraction (Perfect Agent): Rendezvous at helipad": 158,
	"Carrington Villa (Perfect Agent): Eliminate rooftop snipers": 159,
	"Carrington Villa (Perfect Agent): Activate wind generator": 160,
	"Carrington Villa (Perfect Agent): Locate and eliminate dataDyne hackers": 161,
	"Carrington Villa (Perfect Agent): Capture dataDyne guard": 162,
	"Carrington Villa (Perfect Agent): Rescue Carrington": 163,
	"Chicago (Perfect Agent): Retrieve drop point equipment": 164,
	"Chicago (Perfect Agent): Attach tracer to limousine": 165,
	"Chicago (Perfect Agent): Prepare escape route": 166,
	"Chicago (Perfect Agent): Create vehicular diversion": 167,
	"Chicago (Perfect Agent): Gain entry to G5 Building": 168,
	"G5 Building (Perfect Agent): Disable damping field generator": 169,
	"G5 Building (Perfect Agent): Deactivate laser grid systems": 170,
	"G5 Building (Perfect Agent): Holograph meeting conspirators": 171,
	"G5 Building (Perfect Agent): Retrieve Dr. Caroll backup from safe": 172,
	"G5 Building (Perfect Agent): Exit building": 173,
	"A51 Infiltration (Perfect Agent): Shut down air intercept radar": 174,
	"A51 Infiltration (Perfect Agent): Plant comms device on antenna": 175,
	"A51 Infiltration (Perfect Agent): Disable all robot interceptors": 176,
	"A51 Infiltration (Perfect Agent): Gain access to hangar lift": 177,
	"A51 Infiltration (Perfect Agent): Make contact with CI spy": 178,
	"A51 Rescue (Perfect Agent): Destroy computer records": 179,
	"A51 Rescue (Perfect Agent): Locate conspiracy evidence": 180,
	"A51 Rescue (Perfect Agent): Obtain and use lab technician disguise": 181,
	"A51 Rescue (Perfect Agent): Gain access to autospy lab": 182,
	"A51 Rescue (Perfect Agent): Rescue the crash Survivor": 183,
	"A51 Escape (Perfect Agent): Locate alien tech medpack": 184,
	"A51 Escape (Perfect Agent): Rendezvous with CI spy": 185,
	"A51 Escape (Perfect Agent): Locate secret hangar": 186,
	"A51 Escape (Perfect Agent): Revive Maian Bodyguard": 187,
	"A51 Escape (Perfect Agent): Escape from Area 51": 188,
	"Air Base (Perfect Agent): Obtain disguise and enter base": 189,
	"Air Base (Perfect Agent): Check in equipment": 190,
	"Air Base (Perfect Agent): Subvert security monitoring system": 191,
	"Air Base (Perfect Agent): Obtain flight plans from safe": 192,
	"Air Base (Perfect Agent): Board Air Force One": 193,
	"Air Force One (Perfect Agent): Locate and retrieve equipment": 194,
	"Air Force One (Perfect Agent): Locate President": 195,
	"Air Force One (Perfect Agent): Get President to escape capsule": 196,
	"Air Force One (Perfect Agent): Secure Air Force One flight path": 197,
	"Air Force One (Perfect Agent): Detach UFO from Air Force One": 198,
	"Crash Site (Perfect Agent): Retrieve Presidential medical scanner": 199,
	"Crash Site (Perfect Agent): Activate distress beacon": 200,
	"Crash Site (Perfect Agent): Shut down enemy jamming device": 201,
	"Crash Site (Perfect Agent): Retire Presidential clone": 202,
	"Crash Site (Perfect Agent): Locate and rescue President": 203,
	"Pelagic II (Perfect Agent): Disable primary power source": 204,
	"Pelagic II (Perfect Agent): Secure laboratories and research data": 205,
	"Pelagic II (Perfect Agent): Deactivate GPS and autopilot": 206,
	"Pelagic II (Perfect Agent): Activate Moon Pool lift": 207,
	"Pelagic II (Perfect Agent): Rendezvous and escape with Elvis": 208,
	"Deep Sea (Perfect Agent): Reactivate teleportals": 209,
	"Deep Sea (Perfect Agent): Disable Cetan megaweapon": 210,
	"Deep Sea (Perfect Agent): Secure control room": 211,
	"Deep Sea (Perfect Agent): Restore Dr. Caroll's personality": 212,
	"Deep Sea (Perfect Agent): Escape from Cetan ship": 213,
	"CI Defense (Perfect Agent): Reactivate automatic defenses": 214,
	"CI Defense (Perfect Agent): Release hostages": 215,
	"CI Defense (Perfect Agent): Retrieve experimental weapon": 216,
	"CI Defense (Perfect Agent): Destroy sensitive information": 217,
	"CI Defense (Perfect Agent): Deactivate bomb": 218,
	"Attack Ship (Perfect Agent): Disable shield system": 219,
	"Attack Ship (Perfect Agent): Open hangar doors": 220,
	"Attack Ship (Perfect Agent): Access navigational systems": 221,
	"Attack Ship (Perfect Agent): Sabotage engine systems": 222,
	"Attack Ship (Perfect Agent): Gain control of bridge": 223,
	"Skedar Ruins (Perfect Agent): Identify temple targets": 224,
	"Skedar Ruins (Perfect Agent): Activate bridge": 225,
	"Skedar Ruins (Perfect Agent): Gain access to Inner Sanctum": 226,
	"Skedar Ruins (Perfect Agent): Destroy secret Skedar army": 227,
	"Skedar Ruins (Perfect Agent): Assassinate Skedar leader": 228,
	"Mr. Blonde's Revenge (Perfect Agent): Plant explosive device in lab lift": 229,
	"Mr. Blonde's Revenge (Perfect Agent): Eliminate dataDyne Captain": 230,
	"Mr. Blonde's Revenge (Perfect Agent): Locate and escort Cassandra to helipad": 231,
	"Maian SOS (Perfect Agent): Sabotage enemy medical experiment": 234,
	"Maian SOS (Perfect Agent): Destroy captured Maian saucer": 235,
	"Maian SOS (Perfect Agent): Activate distress signal": 236,
	"WAR! (Perfect Agent): Kill Skedar King": 239,
	"WAR! (Perfect Agent): Kill Skedar King 2": 240,
	"WAR! (Perfect Agent): Kill Skedar King 3": 241,	
	"The Duel (Perfect Agent): Defeat dataDyne guard": 244,
	"The Duel (Perfect Agent): Defeat Jonathan Dark": 245,
	"The Duel (Perfect Agent): Defeat Trent Easton": 246,
    "Complete: dD Defection (Agent)": 247,
    "Complete: dD Defection (Special Agent)": 248,
    "Complete: dD Defection (Perfect Agent)": 249,
    "Complete: dD Investigation (Agent)": 250,
    "Complete: dD Investigation (Special Agent)": 251,
    "Complete: dD Investigation (Perfect Agent)": 252,
    "Complete: dD Extraction (Agent)": 253,
    "Complete: dD Extraction (Special Agent)": 254,
    "Complete: dD Extraction (Perfect Agent)": 255,
    "Complete: Carrington Villa (Agent)": 256,
    "Complete: Carrington Villa (Special Agent)": 257,
    "Complete: Carrington Villa (Perfect Agent)": 258,
    "Complete: Chicago (Agent)": 259,
    "Complete: Chicago (Special Agent)": 260,
    "Complete: Chicago (Perfect Agent)": 261,
    "Complete: G5 Building (Agent)": 262,
    "Complete: G5 Building (Special Agent)": 263,
    "Complete: G5 Building (Perfect Agent)": 264,
    "Complete: A51 Infiltration (Agent)": 265,
    "Complete: A51 Infiltration (Special Agent)": 266,
    "Complete: A51 Infiltration (Perfect Agent)": 267,
    "Complete: A51 Rescue (Agent)": 268,
    "Complete: A51 Rescue (Special Agent)": 269,
    "Complete: A51 Rescue (Perfect Agent)": 270,
    "Complete: A51 Escape (Agent)": 271,
    "Complete: A51 Escape (Special Agent)": 272,
    "Complete: A51 Escape (Perfect Agent)": 273,
    "Complete: Air Base (Agent)": 274,
    "Complete: Air Base (Special Agent)": 275,
    "Complete: Air Base (Perfect Agent)": 276,
    "Complete: Air Force One (Agent)": 277,
    "Complete: Air Force One (Special Agent)": 278,
    "Complete: Air Force One (Perfect Agent)": 279,
    "Complete: Crash Site (Agent)": 280,
    "Complete: Crash Site (Special Agent)": 281,
    "Complete: Crash Site (Perfect Agent)": 282,
    "Complete: Pelagic II (Agent)": 283,
    "Complete: Pelagic II (Special Agent)": 284,
    "Complete: Pelagic II (Perfect Agent)": 285,
    "Complete: Deep Sea (Agent)": 286,
    "Complete: Deep Sea (Special Agent)": 287,
    "Complete: Deep Sea (Perfect Agent)": 288,
    "Complete: CI Defense (Agent)": 289,
    "Complete: CI Defense (Special Agent)": 290,
    "Complete: CI Defense (Perfect Agent)": 291,
    "Complete: Attack Ship (Agent)": 292,
    "Complete: Attack Ship (Special Agent)": 293,
    "Complete: Attack Ship (Perfect Agent)": 294,
    "Complete: Skedar Ruins (Agent)": 295,
    "Complete: Skedar Ruins (Special Agent)": 296,
    "Complete: Skedar Ruins (Perfect Agent)": 297,
    "Complete: Mr. Blonde's Revenge (Agent)": 298,
    "Complete: Mr. Blonde's Revenge (Special Agent)": 299,
    "Complete: Mr. Blonde's Revenge (Perfect Agent)": 300,
    "Complete: Maian SOS (Agent)": 301,
    "Complete: Maian SOS (Special Agent)": 302,
    "Complete: Maian SOS (Perfect Agent)": 303,
    "Complete: WAR! (Agent)": 304,
    "Complete: WAR! (Special Agent)": 305,
    "Complete: WAR! (Perfect Agent)": 306,
    "Complete: The Duel (Agent)": 307,
    "Complete: The Duel (Special Agent)": 308,
    "Complete: The Duel (Perfect Agent)": 309,
	"Complete: Challenge 1": 310,
	"Complete: Challenge 2": 311,
	"Complete: Challenge 3": 312,
	"Complete: Challenge 4": 313,
	"Complete: Challenge 5": 314,
	"Complete: Challenge 6": 315,
	"Complete: Challenge 7": 316,
	"Complete: Challenge 8": 317,
	"Complete: Challenge 9": 318,
	"Complete: Challenge 10": 319,
	"Complete: Challenge 11": 320,
	"Complete: Challenge 12": 321,
	"Complete: Challenge 13": 322,
	"Complete: Challenge 14": 323,
	"Complete: Challenge 15": 324,
	"Complete: Challenge 16": 325,
	"Complete: Challenge 17": 326,
	"Complete: Challenge 18": 327,
	"Complete: Challenge 19": 328,
	"Complete: Challenge 20": 329,
	"Complete: Challenge 21": 330,
	"Complete: Challenge 22": 331,
	"Complete: Challenge 23": 332,
	"Complete: Challenge 24": 333,
	"Complete: Challenge 25": 334,
	"Complete: Challenge 26": 335,
	"Complete: Challenge 27": 336,
	"Complete: Challenge 28": 337,
	"Complete: Challenge 29": 338,
	"Complete: Challenge 30": 339,
    "Firing Range: Falcon 2 - Bronze": 340,
    "Firing Range: Falcon 2 - Silver": 341,
    "Firing Range: Falcon 2 - Gold": 342,
    "Firing Range: Falcon 2 (Silencer) - Bronze": 343,
    "Firing Range: Falcon 2 (Silencer) - Silver": 344,
    "Firing Range: Falcon 2 (Silencer) - Gold": 345,
    "Firing Range: Falcon 2 (Scope) - Bronze": 346,
    "Firing Range: Falcon 2 (Scope) - Silver": 347,
    "Firing Range: Falcon 2 (Scope) - Gold": 348,
    "Firing Range: MagSec 4 - Bronze": 349,
    "Firing Range: MagSec 4 - Silver": 350,
    "Firing Range: MagSec 4 - Gold": 351,
    "Firing Range: Mauler - Bronze": 352,
    "Firing Range: Mauler - Silver": 353,
    "Firing Range: Mauler - Gold": 354,
    "Firing Range: Phoenix - Bronze": 355,
    "Firing Range: Phoenix - Silver": 356,
    "Firing Range: Phoenix - Gold": 357,
    "Firing Range: DY357 Magnum - Bronze": 358,
    "Firing Range: DY357 Magnum - Silver": 359,
    "Firing Range: DY357 Magnum - Gold": 360,
    "Firing Range: DY357-LX - Bronze": 361,
    "Firing Range: DY357-LX - Silver": 362,
    "Firing Range: DY357-LX - Gold": 363,
    "Firing Range: CMP150 - Bronze": 364,
    "Firing Range: CMP150 - Silver": 365,
    "Firing Range: CMP150 - Gold": 366,
    "Firing Range: Cyclone - Bronze": 367,
    "Firing Range: Cyclone - Silver": 368,
    "Firing Range: Cyclone - Gold": 369,
    "Firing Range: Callisto NTG - Bronze": 370,
    "Firing Range: Callisto NTG - Silver": 371,
    "Firing Range: Callisto NTG - Gold": 372,
    "Firing Range: RC-P120 - Bronze": 373,
    "Firing Range: RC-P120 - Silver": 374,
    "Firing Range: RC-P120 - Gold": 375,
    "Firing Range: Laptop Gun - Bronze": 376,
    "Firing Range: Laptop Gun - Silver": 377,
    "Firing Range: Laptop Gun - Gold": 378,
    "Firing Range: Dragon - Bronze": 379,
    "Firing Range: Dragon - Silver": 380,
    "Firing Range: Dragon - Gold": 381,
    "Firing Range: K7 Avenger - Bronze": 382,
    "Firing Range: K7 Avenger - Silver": 383,
    "Firing Range: K7 Avenger - Gold": 384,
    "Firing Range: AR34 - Bronze": 385,
    "Firing Range: AR34 - Silver": 386,
    "Firing Range: AR34 - Gold": 387,
    "Firing Range: SuperDragon - Bronze": 388,
    "Firing Range: SuperDragon - Silver": 389,
    "Firing Range: SuperDragon - Gold": 390,
    "Firing Range: Shotgun - Bronze": 391,
    "Firing Range: Shotgun - Silver": 392,
    "Firing Range: Shotgun - Gold": 393,
    "Firing Range: Reaper - Bronze": 394,
    "Firing Range: Reaper - Silver": 395,
    "Firing Range: Reaper - Gold": 396,
    "Firing Range: Sniper Rifle - Bronze": 397,
    "Firing Range: Sniper Rifle - Silver": 398,
    "Firing Range: Sniper Rifle - Gold": 399,
    "Firing Range: FarSight XR-20 - Bronze": 400,
    "Firing Range: FarSight XR-20 - Silver": 401,
    "Firing Range: FarSight XR-20 - Gold": 402,
    "Firing Range: Devastator - Bronze": 403,
    "Firing Range: Devastator - Silver": 404,
    "Firing Range: Devastator - Gold": 405,
    "Firing Range: Rocket Launcher - Bronze": 406,
    "Firing Range: Rocket Launcher - Silver": 407,
    "Firing Range: Rocket Launcher - Gold": 408,
    "Firing Range: Slayer - Bronze": 409,
    "Firing Range: Slayer - Silver": 410,
    "Firing Range: Slayer - Gold": 411,
    "Firing Range: Combat Knife - Bronze": 412,
    "Firing Range: Combat Knife - Silver": 413,
    "Firing Range: Combat Knife - Gold": 414,
    "Firing Range: Crossbow - Bronze": 415,
    "Firing Range: Crossbow - Silver": 416,
    "Firing Range: Crossbow - Gold": 417,
    "Firing Range: Tranquilizer - Bronze": 418,
    "Firing Range: Tranquilizer - Silver": 419,
    "Firing Range: Tranquilizer - Gold": 420,
    "Firing Range: Laser - Bronze": 421,
    "Firing Range: Laser - Silver": 422,
    "Firing Range: Laser - Gold": 423,
    "Firing Range: Grenade - Bronze": 424,
    "Firing Range: Grenade - Silver": 425,
    "Firing Range: Grenade - Gold": 426,
    # "Firing Range: N-Bomb - Bronze": 427,
    # "Firing Range: N-Bomb - Silver": 428,
    # "Firing Range: N-Bomb - Gold": 429,
    "Firing Range: Timed Mine - Bronze": 430,
    "Firing Range: Timed Mine - Silver": 431,
    "Firing Range: Timed Mine - Gold": 432,
    "Firing Range: Proximity Mine - Bronze": 433,
    "Firing Range: Proximity Mine - Silver": 434,
    "Firing Range: Proximity Mine - Gold": 435,
    "Firing Range: Remote Mine - Bronze": 436,
    "Firing Range: Remote Mine - Silver": 437,
    "Firing Range: Remote Mine - Gold": 438,
    "Device Training: Data Uplink": 439,
    "Device Training: ECM Mine": 440,
    "Device Training: CamSpy": 441,
    "Device Training: Night Vision": 442,
    "Device Training: Door Decoder": 443,
    "Device Training: R-Tracker": 444,
    "Device Training: IR Scanner": 445,
    "Device Training: X-Ray Scanner": 446,
    "Device Training: Disguise": 447,
    "Device Training: Cloaking Device": 448,
    "Holotraining 1: Looking Around": 449,
    "Holotraining 2: Movement 1": 450,
    "Holotraining 3: Movement 2": 451,
    "Holotraining 4: Unarmed Combat 1": 452,
    "Holotraining 5: Unarmed Combat 2": 453,
    "Holotraining 6: Live Combat 1": 454,
    "Holotraining 7: Live Combat 2": 455,
    "Cheat Unlock: Complete dD Defection": 456,
    "Cheat Unlock: Complete dD Investigation": 457,
    "Cheat Unlock: Complete dD Extraction": 458,
    "Cheat Unlock: Complete Carrington Villa": 459,
    "Cheat Unlock: Complete Chicago": 460,
    "Cheat Unlock: Complete G5 Building": 461,
    "Cheat Unlock: Complete A51 Infiltration": 462,
    "Cheat Unlock: Complete A51 Rescue": 463,
    "Cheat Unlock: Complete A51 Escape": 464,
    "Cheat Unlock: Complete Air Base": 465,
    "Cheat Unlock: Complete Air Force One": 466,
    "Cheat Unlock: Complete Crash Site": 467,
    "Cheat Unlock: Complete Pelagic II" : 468,
    "Cheat Unlock: Complete Deep Sea": 469,
    "Cheat Unlock: Complete CI Defense": 470,
    "Cheat Unlock: Complete Attack Ship": 471,
    "Cheat Unlock: Complete Skedar Ruins": 472,
    "Cheat Unlock: Complete dD Defection (Special Agent) in under 1:30": 473,
    "Cheat Unlock: Complete dD Investigation (Perfect Agent) in under 6:30": 474,
    "Cheat Unlock: Complete dD Extraction (Agent) in under 2:03": 475,
    "Cheat Unlock: Complete Carrington Villa (Special Agent) in under 2:30": 476,
    "Cheat Unlock: Complete Chicago (Perfect Agent) in under 2:00": 477,
    "Cheat Unlock: Complete G5 Building (Agent) in under 1:40": 478,
    "Cheat Unlock: Complete A51 Infiltration (Special Agent) in under 5:00": 479,
    "Cheat Unlock: Complete A51 Rescue (Perfect Agent) in under 7:59": 480,
    "Cheat Unlock: Complete A51 Escape (Agent) in under 3:50": 481,
    "Cheat Unlock: Complete Air Base (Special Agent) in under 3:11": 482,
    "Cheat Unlock: Complete Air Force One (Perfect Agent) in under 3:55": 483,
    "Cheat Unlock: Complete Crash Site (Agent) in under 2:50": 484,
    "Cheat Unlock: Complete Pelagic II (Special Agent) in under 7:07": 485,
    "Cheat Unlock: Complete Deep Sea (Perfect Agent) in under 7:27": 486,
    "Cheat Unlock: Complete CI Defense (Agent) in under 1:45": 487,
    "Cheat Unlock: Complete Attack Ship (Special Agent) in under 5:17": 488,
    "Cheat Unlock: Complete Skedar Ruins (Perfect Agent) in under 5:31": 489,
    "Cheat Unlock: Get gold on Falcon 2, Falcon 2 (Silencer), and Falcon 2 (Scope)": 490,
    "Cheat Unlock: Get gold on MagSec 4, Mauler, Phoenix, DY357 Magnum, and DY357-LX": 491,
    "Cheat Unlock: Get gold on CMP150, Cyclone, Callisto NTG, and RC-P120": 492,
    "Cheat Unlock: Get gold on Laptop Gun, Dragon, K7 Avenger, AR34, and SuperDragon": 493,
    "Cheat Unlock: Get gold on Shotgun, Sniper Rifle, Rocket Launcher, and Slayer": 494,
    "Cheat Unlock: Get gold on Timed Mine, Proximity Mine, and Remote Mine": 495,
    "Cheat Unlock: Get gold on FarSight XR-20, Crossbow, Combat Knife, and Grenade": 496,
    "Cheat Unlock: Get gold on Tranquilizer, Reaper, and Devastator": 497,
    "Collect All Stars": 498,
    # "Complete Challenges: Unused First Unlock": 499,
    "Complete 1 Challenge: FarSight XR-20 Unlock": 500,
    "Complete 7 Challenges: Tranquilizer Unlock": 501,
    "Complete 4 Challenges: SuperDragon Unlock": 502,
    "Complete 13 Challenges: Slayer Unlock": 503,
    "Complete 3 Challenges: Falcon 2 (Silencer) Unlock": 504,
    "Complete 8 Challenges: Falcon 2 (Scope) Unlock": 505,
    "Complete 16 Challenges: Mauler Unlock": 506,
    "Complete 14 Challenges: Phoenix Unlock": 507,
    "Complete 20 Challenges: DY357-LX Unlock": 508,
    "Complete 17 Challenges: Callisto NTG Unlock": 509,
    "Complete 5 Challenges: Laptop Gun Unlock": 510,
    # "Complete Challenges: K7 Avenger Unlock": 511,
    "Complete 19 Challenges: RC-P120 Unlock": 512,
    "Complete 2 Challenges: Shotgun Unlock": 513,
    "Complete 9 Challenges: Reaper Unlock": 514,
    "Complete 11 Challenges: Devastator Unlock": 515,
    "Complete 18 Challenges: Crossbow Unlock": 516,
    "Complete 21 Challenges: N-Bomb Unlock": 517,
    "Complete 12 Challenges: Proximity Mine Unlock": 518,
    "Complete 6 Challenges: Remote Mine Unlock": 519,
    # "Complete Challenges: X-Ray Scanner Unlock": 520,
    # "Complete Challenges: Shield Unlock": 521,
    "Complete 10 Challenges: Cloaking Device Unlock": 522,
    "Complete 15 Challenges: Combat Boost Unlock": 523,
    "Complete 7 Challenges: Hard Bot Difficulty Unlock": 524,
    "Complete 12 Challenges: Perfect Bot Difficulty Unlock": 525,
    # "Complete Challenges: Unused 1B Unlock": 526,
    "Complete 22 Challenges: Dark Bot Difficulty Unlock": 527,
    "Complete 8 Challenges: Slow Motion Unlock": 528,
    "Complete 3 Challenges: One-Hit Kills Unlock": 529,
    # "Complete Challenges: King of the Hill Unlock": 530,
    "Complete 2 Challenges: Hold the Briefcase Unlock": 531,
    "Complete 4 Challenges: Capture the Case Unlock": 532,
    # "Complete Challenges: Unused 22 Unlock": 533,
    "Complete 17 Challenges: Car Park Unlock": 534,
    "Complete 1 Challenge: Complex Unlock": 535,
    "Complete 3 Challenges: Warehouse Unlock": 536,
    "Complete 5 Challenges: Ravine Unlock": 537,
    "Complete 6 Challenges: Temple Unlock": 538,
    "Complete 9 Challenges: G5 Building Unlock": 539,
    "Complete 11 Challenges: Grid Unlock": 540,
    "Complete 12 Challenges: Felicity Unlock": 541,
    "Complete 14 Challenges: Villa Unlock": 542,
    "Complete 16 Challenges: Sewers Unlock": 543,
    "Complete 22 Challenges: Ruins Unlock": 544,
    "Complete 18 Challenges: Base Unlock": 545,
    # "Complete Challenges: Unused 2F Unlock": 546,
    "Complete 20 Challenges: Fortress Unlock": 547,
    # "Complete Challenges: Unused 31 Unlock": 548,
    "Complete 1 Challenge: dataDyne Female Guard Unlock": 549,
    "Complete 2 Challenges: Office Suit and Office Casual Unlock": 550,
    "Complete 4 Challenges: Carrington Villa Outfits Unlock": 551,
    "Complete 5 Challenges: Trent Unlock": 552,
    "Complete 5 Challenges: NSA Lackey Unlock": 553,
    "Complete 6 Challenges: G5 Building Outfits Unlock": 554,
    "Complete 7 Challenges: Mr. Blonde Unlock": 555,
    "Complete 9 Challenges: CIA Agent and FBI Agent Unlock": 556,
    "Complete 10 Challenges: A51 Infiltration Outfits Unlock": 557,
    "Complete 11 Challenges: Lab Technician Outfits Unlock": 558,
    "Complete 12 Challenges: Biotechnician Unlock": 559,
    "Complete 14 Challenges: Elvis and Maian Soldier Unlock": 560,
    "Complete 17 Challenges: Alaskan Guard Unlock": 561,
    "Complete 16 Challenges: Air Force One Outfits Unlock": 562,
    "Complete 7 Challenges: 8 Bots and Dinner Jacket Outfits Unlock": 563,
    "Complete 18 Challenges: Formal Outfits and President Unlock": 564,
    "Complete 19 Challenges: President's Clone Unlock": 565,
    "Complete 18 Challenges: Presidential Security Unlock": 566,
    "Complete 19 Challenges: NSA Bodyguard Unlock": 567,
    "Complete 24 Challenges: Pelagic II Outfits Unlock": 568,
    "Complete 8 Challenges: Joanna Trench Unlock": 569,
    # "Complete Challenges: Unused Jo Snow Unlock": 570,
    # "Complete Challenges: Unused 48 Unlock": 571,
    # "Complete Challenges: Unused 49 Unlock": 572,
    "Complete 17 Challenges: Joanna Arctic Unlock": 573,
    # "Complete Challenges: Unused 4B Unlock": 574,
    # "Complete Challenges: Jonathan Unlock": 575,
    "Complete 12 Challenges: Pop a Cap Unlock": 576,
    "Complete 6 Challenges: Hacker Central Unlock": 577,
    # "Complete Challenges: Laser Unlock": 578,
    "Complete G5 Building (Agent): Bottom Exit": 579,
    "Complete G5 Building (Agent): Upper Exit": 580,
    "Complete G5 Building (Special Agent): Bottom Exit": 581,
    "Complete G5 Building (Special Agent): Upper Exit": 582,
    "Complete G5 Building (Perfect Agent): Bottom Exit": 583,
    "Complete G5 Building (Perfect Agent): Upper Exit": 584,
    "Complete A51 Escape (Agent): UFO Escape": 585,
    "Complete A51 Escape (Agent): Alternate Escape": 586,
    "Complete A51 Escape (Special Agent): UFO Escape": 587,
    "Complete A51 Escape (Special Agent): Alternate Escape": 588,
    "Complete A51 Escape (Perfect Agent): UFO Escape": 589,
    "Complete A51 Escape (Perfect Agent): Alternate Escape": 590,
    "Complete Air Base (Agent): Shuttle Exit": 591,
    "Complete Air Base (Agent): Ladder Exit": 592,
    "Complete Air Base (Special Agent): Shuttle Exit": 593,
    "Complete Air Base (Special Agent): Ladder Exit": 594,
    "Complete Air Base (Perfect Agent): Shuttle Exit": 595,
    "Complete Air Base (Perfect Agent): Ladder Exit": 596,
    "dD Defection (Agent/Special): 3F Shield": 2010,
    "dD Defection: 2F double Falcon 2 (silencer)": 2033,
    "dD Defection: 2F Laptop Gun": 2466,
    "dD Defection: 2F Falcon 2 (silencer) (on right)": 2468,
    "dD Defection: 2F Falcon 2 (silencer) (on left)": 2469,
    "dD Defection: 3F tiny ammo box (on corner desk)": 2470,
    "dD Defection: 3F tiny ammo box (on table near couch)": 2471,
    "dD Defection: 2F tiny ammo box (on desk across the stairs)": 2472,
    "dD Defection: 2F tiny ammo box (on desk across the elevator)": 2473,
    "dD Defection: 2F Falcon 2 (silencer) (on desk)": 2474,
    "dD Defection: 2F tiny ammo box (under stairs)": 2475,
    "dD Defection: 1F CMP150 (on right of front desk)": 2605,
    "dD Defection: 1F CMP150 (on left of front desk)": 2606,
    "dD Defection (Agent): 1F Shield": 2607,
    "dD Investigation: ammo box (front of room above the K7 Avenger)": 4625,
    "dD Investigation: ammo box (back of room above the K7 Avenger)": 4626,
    "dD Investigation: ammo box (front of room with one scientist)": 4627,
    "dD Investigation: ammo box (back of room with one scientist)": 4628,
    "dD Investigation: ammo box (front of Night Vision room)": 4629,
    "dD Investigation: ammo box (back of Night Vision room)": 4630,
    "dD Investigation: ammo box (front of room near two scientists)": 4631,
    "dD Investigation: ammo box (back of room near two scientists)": 4632,
    "dD Investigation: CMP150 (on front of table)": 4633,
    "dD Investigation: CMP150 (on back of table)": 4634,
    "dD Investigation: CMP150 (left of secret weapons compartment)": 4635,
    "dD Investigation: CMP150 (right of secret weapons compartment)": 4636,
    "dD Investigation: Proximity Mine (in radioactive room)": 4637,
    "dD Investigation (Agent): Shield (on crate)": 4638,
    "dD Investigation (Agent/Special): Shield (behind the glass)": 4639,
    "dD Extraction: 1F DY357 Magnum (from fifth guard)": 6005,
    "dD Extraction (Agent): 2F Shield": 6120,
    "dD Extraction: 4F Rocket Launcher": 6452,
    "dD Extraction: 4F Grenade (on Cassandra's desk)": 6466,
    "dD Extraction: 4F Dragon (in hidden room in Cassandra's office)": 6467,
    "dD Extraction: Rocket ammo box (on left)": 6516,
    "dD Extraction: Rocket ammo box (on right)": 6519,
    "Carrington Villa: Devastator (in helipad crate)": 8000,
    "Carrington Villa: 1st ammo box (in crate on observatory path)": 8001,
    "Carrington Villa: 2nd ammo box (in crate on observatory path)": 8002,
    "Carrington Villa: 3rd ammo box (in crate on observatory path)": 8003,
    "Carrington Villa: 4th ammo box (in crate on observatory path)": 8004,
    "Carrington Villa: 5th ammo box (in crate on observatory path)": 8005,
    "Carrington Villa: 6th ammo box (in crate on observatory path)": 8006,
    "Carrington Villa: 7th ammo box (in crate on observatory path)": 8007,
    "Carrington Villa: 8th ammo box (in crate on observatory path)": 8008,
    "Carrington Villa: 9th ammo box (in crate on observatory path)": 8009,
    "Carrington Villa (Perfect Agent): Sniper Rifle (in the bathroom)": 8085,
    "Carrington Villa: double CMP150 (from sniper near the helipad)": 8410,
    "Carrington Villa (Agent): Shield (on helipad crate)": 8568,
    "Carrington Villa (Agent): Shield (in the bathroom)": 8569,
    "Chicago: BombSpy (in the dumpster)": 10000,
    "Chicago: double Falcon 2 (scope) (in the Pond Punk)": 10287,
    "Chicago (Agent): Shield (near the taxi)": 10289,
    "Chicago (Agent/Special): Shield (under stairs near Pond Punk)": 10290,
    "G5 Building: Crossbow (after knocking out the second guard)": 12000,
    "G5 Building (Agent/Special): Shield (on stairs to the upper exit)": 12086,
    "G5 Building: N-Bomb (near the upper exit)": 12149,
    "G5 Building (Agent): Shield (in room before the laser grids)": 12150,
    "A51 Infiltration: Rocket Launcher (in mine field)": 14052,
    "A51 Infiltration: double MagSec 4 (after placing comms rider)": 14053,
    "A51 Infiltration (Agent): Shield (near hoverbike)": 14150,
    "A51 Infiltration (Agent/Special): Shield (in the crawl space)": 15381,
    "A51 Rescue (Agent): Shield (guard past first elevator)": 16004,
    "A51 Rescue: Phoenix (past locked hangar door)": 16905,
    "A51 Rescue: double Falcon 2 (silencer) (hidden in barrel)": 16987,
    "A51 Rescue (Agent/Special): Shield (on desk near computer)": 17140,
    "A51 Escape: double Falcon 2 (scope) (behind you at the start)": 18036,
    "A51 Escape (Agent): Shield (dropped by biotechnician)": 18040,
    "A51 Escape (Agent/Special): Shield (behind locked medical containment doors)": 18895,
    "A51 Escape: Remote Mine (in first room with guards)": 19383,
    "Air Base (Agent): Shield (dropped by NSA Lackey)": 20017,
    "Air Base: double DY357 Magnum (after knocking out all NSA Lackeys)": 20018,
    "Air Base: Proximity Mine (past the cave)": 20181,
    "Air Base (Agent/Special): Shield (in the safe)": 20214,
    "Air Force One: Cyclone (in room right of stairs)": 22203,
    "Air Force One: Cyclone (in room left of stairs)": 22204,
    "Air Force One (Agent/Special): Shield (in piano room)": 22363,
    "Air Force One (Agent): Shield (in small kitchen)": 22364,
    "Crash Site: DY357-LX (from disarming Trent)": 24001,
    "Crash Site (Agent/Special): Shield (behind President's clone)": 24144,
    "Crash Site (Agent): Shield (near the crashed UFO)": 24262, 
    "Crash Site: Proximity Mine (from Elvis before doing any objective)": 24263, # Shares same pad as Shield (need to add one for the location)
    "Pelagic II: double Falcon 2 (silencer) (without triggering the alarm)": 26052,
    "Pelagic II (Agent): Shield (on the helipad)": 26541,
    "Pelagic II (Agent/Special): Shield (on the sub hangar crate)": 26542,
    "Deep Sea: Proximity Mine (from guard in 2nd room with cloaked guards)": 28008,
    "Deep Sea (Agent/Special): Shield (on the left path)": 28018,
    # "Deep Sea (Agent): Shield (dropped from guard)": 28026,
    # "Deep Sea: Shotgun (near Shield on the left path)": 28063,
    "CI Defense: Devastator (dropped after saving most of the hostages)": 30000,
    "CI Defense (Agent/Special): Basement Shield": 30146,
    "CI Defense (Agent): 2F Shield": 30648,
    "Attack Ship: double Mauler (dropped from Skedar in final room)": 32045,
    "Attack Ship (Perfect Agent): De Vries' Necklace": 32051,
    "Attack Ship: Slayer (in the room past green chambers)": 32466,
    "Attack Ship (Agent/Special): Shield (on table)": 32499,
    "Skedar Ruins: double Phoenix (near the gap)": 34050,
    "Skedar Ruins (Agent/Special): Shield (area past the gap to the right)": 34186,
    "Skedar Ruins (Agent): Shield (behind the fallen pillar)": 34337,
    "Mr. Blonde's Revenge (Agent/Special): 3F Shield": 36010,
    "Mr. Blonde's Revenge: 1F double CMP150 (from guard near bottom elevator)": 36015,
    "Mr. Blonde's Revenge (Perfect Agent): double Falcon 2 (from dataDyne Captain)": 36033,
    "Mr. Blonde's Revenge: 2F Laptop Gun": 36466,
    "Mr. Blonde's Revenge: 2F Falcon 2 (on right)": 36468,
    "Mr. Blonde's Revenge: 2F Falcon 2 (on left)": 36469,
    "Mr. Blonde's Revenge: 3F tiny ammo box (on corner desk)": 36470,
    "Mr. Blonde's Revenge: 3F tiny ammo box (on table near couch)": 36471,
    "Mr. Blonde's Revenge: 2F tiny ammo box (on desk across the stairs)": 36472,
    "Mr. Blonde's Revenge: 2F tiny ammo box (on desk across the elevator)": 36473,
    "Mr. Blonde's Revenge: 2F Falcon 2 (on desk)": 36474,
    "Mr. Blonde's Revenge: 2F tiny ammo box (under stairs)": 36475,
    "Mr. Blonde's Revenge: 1F CMP150 (on right of front desk)": 36605,
    "Mr. Blonde's Revenge: 1F CMP150 (on left of front desk)": 36606,
    "Mr. Blonde's Revenge (Agent): 1F Shield": 36607,
    "Maian SOS: double DY357-LX (from dual-wielding guard)": 38011,
    "Maian SOS: Psychosis Gun (on desk near the start)": 38919,
    "dD Central: Top Glass Railing (stairs between roof and 4F)": 40291, # 273
    "dD Central: Bottom Glass Railing (stairs between roof and 4F)": 40292, # 274
    "dD Central: Top Window (stairs between roof and 4F)": 40284, # 272
    "dD Central: Middle Window (stairs between roof and 4F)": 40283, # 271
    "dD Central: Bottom Window (stairs between roof and 4F)": 40257, # 244
    "dD Central: 4F Window 1": 40256, # 243
    "dD Central: 4F Window 2": 40240, # 227
    "dD Central: 4F Window 3": 40235, # 222
    "dD Central: 4F Window 4": 40231, # 218
    "dD Central: 4F Window 5": 40232, # 219
    "dD Central: 4F Window 6": 40226, # 213
    "dD Central: 4F Window 7": 40225, # 212
    "dD Central: 4F Window 8": 40247, # 234
    "dD Central: 4F Window 9": 40255, # 242
    "dD Central: 4F Glass Railing 1": 40297, # 279
    "dD Central: 4F Glass Railing 2": 40295, # 282
    "dD Central: 4F Glass Railing 3": 40296, # 281
    "dD Central: 4F Glass Railing 4": 40298, # 280
    "dD Central: Cassandra's Office Window (left)": 40280, # 268
    "dD Central: Cassandra's Office Window (middle)": 40281, # 269
    "dD Central: Cassandra's Office Window (right)": 40279, # 267
    "dD Central: Cassandra's Office Window (top)": 40282, # 270
    "dD Central: Top Glass Railing (stairs between 4F and 2F)": 40293, # 275
    "dD Central: Bottom Glass Railing (stairs between 4F and 2F)": 40294, # 276
    "dD Central: Top Window (stairs between 4F and 2F)": 40260, # 247
    "dD Central: Middle Window (stairs between 4F and 2F)": 40258, # 246
    "dD Central: Bottom Window (stairs between 4F and 2F)": 40259, # 245
    "dD Central: 3F Glass 1 (near elevator)": 40274, # 261
    "dD Central: 3F Glass 2 (near elevator)": 40276, # 263
    "dD Central: 3F Glass 3 (near elevator)": 40275, # 262
    "dD Central: 3F Window 1": 40254, # 241
    "dD Central: 3F Window 2": 40248, # 235
    "dD Central: 3F Window 3": 40224, # 211
    "dD Central: 3F Window 4": 40227, # 214
    "dD Central: 3F Window 5": 40233, # 220
    "dD Central: 3F Window 6": 40230, # 217
    "dD Central: 3F Window 7": 40236, # 223
    "dD Central: 3F Window 8": 40239, # 226
    "dD Central: 3F Window 9": 40241, # 228
    "dD Central: 3F Window 10": 40245, # 232
    "dD Central: 3F Window 11": 40244, # 231
    "dD Central: 3F Window 12": 40269, # 256
    "dD Central: 3F Window 13": 40270, # 257
    "dD Central: 3F Window 14": 40267, # 254
    "dD Central: 3F Window 15": 40268, # 255
    "dD Central: 3F Window 16": 40262, # Unreachable on Extraction
    "dD Central: 3F Window 17": 40251, # Unreachable on Extraction
    "dD Central: 3F Window 18": 40252, # Unreachable on Extraction
    "dD Central: 2F Glass 1 (near elevator)": 40273, # 260
    "dD Central: 2F Glass 2 (near elevator)": 40271, # 258
    "dD Central: 2F Glass 3 (near elevator)": 40272, # 259
    "dD Central: 2F Window 1": 40249, # 236
    "dD Central: 2F Window 2": 40223, # 210
    "dD Central: 2F Window 3": 40228, # 215
    "dD Central: 2F Window 4": 40234, # Unreachable on Extraction
    "dD Central: 2F Window 5": 40229, # Unreachable on Extraction
    "dD Central: 2F Window 6": 40237, # 224
    "dD Central: 2F Window 7": 40238, # 225
    "dD Central: 2F Window 8": 40242, # 229
    "dD Central: 2F Window 9": 40246, # 233
    "dD Central: 2F Window 10": 40243, # 230
    "dD Central: 2F Window 11": 40261, # 248
    "dD Central: 2F Window 12": 40263, # 250
    "dD Central: 2F Window 13": 40264, # 251
    "dD Central: 2F Window 14": 40265, # 252
    "dD Central: 2F Window 15": 40266, # 253
    "dD Central: 2F Window 16": 40250, # 237
    "dD Central: 2F Window 17": 40253, # 240
    "dD Central: Left Elevator Glass 1": 40287, # 208 # Left when facing door of elevator 
    "dD Central: Left Elevator Glass 2": 40288, # 209 # Right when facing door of elevator 
    "dD Central: Right Elevator Glass 1": 40289, # 207 # Left when facing door of elevator
    "dD Central: Right Elevator Glass 2": 40290, # 206 # Right when facing door of elevator
    "dD Central: 1F Left Elevator Glass 1": 40584, # 597
    "dD Central: 1F Left Elevator Glass 2": 40589, # 592
    "dD Central: 1F Left Elevator Glass 3": 40591, # 590
    "dD Central: 1F Right Elevator Glass 1": 40588, # 593
    "dD Central: 1F Right Elevator Glass 2": 40590, # 591
    "dD Central: 1F Right Elevator Glass 3": 40592, # 589
    "dD Central: 1F Glass Railing 1": 40585, # 596
    "dD Central: 1F Glass Railing 2": 40586, # 595
    "dD Central: 1F Glass Railing 3": 40587, # 594
    "dD Central: 1F Glass Railing 4": 40593, # 588 # Left from top of stairs 
    "dD Central: 1F Glass Railing 5": 40594, # 587 # Right from top of stairs 
    "dD Investigation: Glass Railing (near cleaning bot)": 42440,
    "dD Investigation: Glass on door (near cleaning bot)": 42350,
    "dD Investigation: Glass 1 (near computer)": 42435,
    "dD Investigation: Glass 2 (near computer)": 42436,
    "dD Investigation: Glass 1 (room with one scientist)": 42448,
    "dD Investigation: Glass 2 (room with one scientist)": 42449,
    "dD Investigation: Glass 3 (room with one scientist)": 42450,
    "dD Investigation: Glass 4 (room with one scientist)": 42451,
    "dD Investigation: Glass 5 (room with one scientist)": 42452,
    "dD Investigation: Glass 6 (room with one scientist)": 42453,
    "dD Investigation: Glass 7 (room with one scientist)": 42454,
    "dD Investigation: Glass 8 (room with one scientist)": 42455,
    "dD Investigation: Glass 1 (room with night vision)": 42461,
    "dD Investigation: Glass 2 (room with night vision)": 42462,
    "dD Investigation: Glass 3 (room with night vision)": 42463,
    "dD Investigation: Glass 4 (room with night vision)": 42464,
    "dD Investigation: Glass 5 (room with night vision)": 42465,
    "dD Investigation: Glass 6 (room with night vision)": 42466,
    "dD Investigation: Glass 7 (room with night vision)": 42467,
    "dD Investigation: Glass 8 (room with night vision)": 42468,
    "dD Investigation: Glass 1 (room near two scientists)": 42456,
    "dD Investigation: Glass 2 (room near two scientists)": 42457,
    "dD Investigation: Glass 3 (room near two scientists)": 42458,
    "dD Investigation: Glass 4 (room near two scientists)": 42459,
    "dD Investigation: Glass 1 (room with glass enclosure)": 42447,
    "dD Investigation: Glass 2 (room with glass enclosure)": 42446,
    "dD Investigation: Glass 3 (room with glass enclosure)": 42445,
    "dD Investigation: Glass on door 1 (sector 3 door)": 42391,
    "dD Investigation: Glass on door 2 (sector 3 door)": 42392,
    "dD Investigation: Glass 1 (big room near the end)": 42441,
    "dD Investigation: Glass 2 (big room near the end)": 42442,
    "dD Investigation: Glass 3 (big room near the end)": 42443,
    "dD Investigation: Glass 4 (big room near the end)": 42444,
    "dD Investigation: Glass 1 (right glass pillar of big room)": 42469,
    "dD Investigation: Glass 2 (right glass pillar of big room)": 42470,
    "dD Investigation: Glass 3 (right glass pillar of big room)": 42471,
    "dD Investigation: Glass 4 (right glass pillar of big room)": 42472,
    "dD Investigation: Glass 5 (right glass pillar of big room)": 42473,
    "dD Investigation: Glass 6 (right glass pillar of big room)": 42474,
    "dD Investigation: Glass 7 (right glass pillar of big room)": 42475,
    "dD Investigation: Glass 8 (right glass pillar of big room)": 42476,
    "dD Investigation: Glass 1 (front left glass pillar of big room)": 42485,
    "dD Investigation: Glass 2 (front left glass pillar of big room)": 42486,
    "dD Investigation: Glass 3 (front left glass pillar of big room)": 42487,
    "dD Investigation: Glass 4 (front left glass pillar of big room)": 42488,
    "dD Investigation: Glass 5 (front left glass pillar of big room)": 42489,
    "dD Investigation: Glass 6 (front left glass pillar of big room)": 42490,
    "dD Investigation: Glass 7 (front left glass pillar of big room)": 42491,
    "dD Investigation: Glass 8 (front left glass pillar of big room)": 42492,
    "dD Investigation: Glass 1 (back left glass pillar of big room)": 42477,
    "dD Investigation: Glass 2 (back left glass pillar of big room)": 42478,
    "dD Investigation: Glass 3 (back left glass pillar of big room)": 42479,
    "dD Investigation: Glass 4 (back left glass pillar of big room)": 42480,
    "dD Investigation: Glass 5 (back left glass pillar of big room)": 42481,
    "dD Investigation: Glass 6 (back left glass pillar of big room)": 42482,
    "dD Investigation: Glass 7 (back left glass pillar of big room)": 42483,
    "dD Investigation: Glass 8 (back left glass pillar of big room)": 42484,
    "Carrington Villa: Glass Bottle 1": 44240,
    "Carrington Villa: Glass Bottle 2": 44239,
    "Carrington Villa: Glass Bottle 3": 44238,
    "Carrington Villa: Glass Bottle 4": 44233,
    "Carrington Villa: Glass Bottle 5": 44234,
    "Carrington Villa: Glass Bottle 6": 44232,
    "Carrington Villa: Glass Bottle 7": 44230,
    "Carrington Villa: Glass Bottle 8": 44235,
    "Carrington Villa: Glass Bottle 9": 44229,
    "Carrington Villa: Glass Bottle 10": 44231,
    "Carrington Villa: Glass Bottle 11": 44236,
    "Carrington Villa: Glass Bottle 12": 44237,
    "Carrington Villa: Glass Bottle 13": 44244,
    "Carrington Villa: Glass Bottle 14": 44241,
    "Carrington Villa: Glass Bottle 15": 44242,
    "Carrington Villa: Glass Bottle 16": 44243,
    "Carrington Villa: Glass Bottle 17": 44245,
    "Carrington Villa: Glass Bottle 18": 44246,
    "Carrington Villa: Glass Bottle 19": 44247,
    "Carrington Villa: Glass Bottle 20": 44248,
    "Carrington Villa: Glass Bottle 21": 44250,
    "Carrington Villa: Glass Bottle 22": 44249,
    "Carrington Villa: Glass Bottle 23": 44251,
    "Carrington Villa: Glass Bottle 24": 44252,
    "Carrington Villa: Glass Bottle 25": 44253,
    "Carrington Villa: Glass Bottle 26": 44254,
    "Carrington Villa: Glass Bottle 27": 44255,
    "Carrington Villa: Glass Bottle 28": 44256,
    "Carrington Villa: Glass Bottle 29": 44257,
    "Carrington Villa: Glass Bottle 30": 44258,
    "Carrington Villa: Glass Bottle 31": 44259,
    "Carrington Villa: Glass Bottle 32": 44260,
    "Carrington Villa: Glass Bottle 33": 44261,
    "Carrington Villa: Glass Bottle 34": 44262,
    "Carrington Villa: Glass Bottle 35": 44263,
    "Carrington Villa: Glass Bottle 36": 44264,
    "Carrington Villa: Glass Bottle 37": 44276,
    "Carrington Villa: Glass Bottle 38": 44275,
    "Carrington Villa: Glass Bottle 39": 44274,
    "Carrington Villa: Glass Bottle 40": 44269,
    "Carrington Villa: Glass Bottle 41": 44270,
    "Carrington Villa: Glass Bottle 42": 44268,
    "Carrington Villa: Glass Bottle 43": 44266,
    "Carrington Villa: Glass Bottle 44": 44271,
    "Carrington Villa: Glass Bottle 45": 44265,
    "Carrington Villa: Glass Bottle 46": 44267,
    "Carrington Villa: Glass Bottle 47": 44272,
    "Carrington Villa: Glass Bottle 48": 44273,
    "Carrington Villa: Glass Bottle 49": 44280,
    "Carrington Villa: Glass Bottle 50": 44277,
    "Carrington Villa: Glass Bottle 51": 44278,
    "Carrington Villa: Glass Bottle 52": 44279,
    "Carrington Villa: Glass Bottle 53": 44281,
    "Carrington Villa: Glass Bottle 54": 44282,
    "Carrington Villa: Glass Bottle 55": 44297,
    "Carrington Villa: Glass Bottle 56": 44291,
    "Carrington Villa: Glass Bottle 57": 44296,
    "Carrington Villa: Glass Bottle 58": 44289,
    "Carrington Villa: Glass Bottle 59": 44290,
    "Carrington Villa: Glass Bottle 60": 44295,
    "Carrington Villa: Glass Bottle 61": 44292,
    "Carrington Villa: Glass Bottle 62": 44294,
    "Carrington Villa: Glass Bottle 63": 44293,
    "Carrington Villa: Glass Bottle 64": 44298,
    "Carrington Villa: Glass Bottle 65": 44299,
    "Carrington Villa: Glass Bottle 66": 44300,
    "Carrington Villa: Glass Bottle 67": 44288,
    "Carrington Villa: Glass Bottle 68": 44287,
    "Carrington Villa: Glass Bottle 69": 44285,
    "Carrington Villa: Glass Bottle 70": 44284,
    "Carrington Villa: Glass Bottle 71": 44283,
    "Carrington Villa: Glass Bottle 72": 44286,
    "Carrington Villa: Glass Bottle 73": 44325,
    "Carrington Villa: Glass Bottle 74": 44326,
    "Carrington Villa: Glass Bottle 75": 44327,
    "Carrington Villa: Glass Bottle 76": 44328,
    "Carrington Villa: Glass Bottle 77": 44329,
    "Carrington Villa: Glass Bottle 78": 44330,
    "Carrington Villa: Glass Bottle 79": 44331,
    "Carrington Villa: Glass Bottle 80": 44332,
    "Carrington Villa: Glass Bottle 81": 44333,
    "Carrington Villa: Glass Bottle 82": 44334,
    "Carrington Villa: Glass Bottle 83": 44335,
    "Carrington Villa: Glass Bottle 84": 44319,
    "Carrington Villa: Glass Bottle 85": 44320,
    "Carrington Villa: Glass Bottle 86": 44321,
    "Carrington Villa: Glass Bottle 87": 44322,
    "Carrington Villa: Glass Bottle 88": 44323,
    "Carrington Villa: Glass Bottle 89": 44324,
    "Carrington Villa: Glass Bottle 90": 44318,
    "Carrington Villa: Glass Bottle 91": 44317,
    "Carrington Villa: Glass Bottle 92": 44316,
    "Carrington Villa: Glass Bottle 93": 44311,
    "Carrington Villa: Glass Bottle 94": 44312,
    "Carrington Villa: Glass Bottle 95": 44310,
    "Carrington Villa: Glass Bottle 96": 44313,
    "Carrington Villa: Glass Bottle 97": 44308,
    "Carrington Villa: Glass Bottle 98": 44307,
    "Carrington Villa: Glass Bottle 99": 44314,
    "Carrington Villa: Glass Bottle 100": 44309,
    "Carrington Villa: Glass Bottle 101": 44315,
    "Carrington Villa: Glass Bottle 102": 44304,
    "Carrington Villa: Glass Bottle 103": 44301,
    "Carrington Villa: Glass Bottle 104": 44302,
    "Carrington Villa: Glass Bottle 105": 44303,
    "Carrington Villa: Glass Bottle 106": 44305,
    "Carrington Villa: Glass Bottle 107": 44306,
    "Chicago: Glass 1 (above stacked barrels)": 46291,
    "Chicago: Glass 2 (above stacked barrels)": 46292,
    "Chicago: Glass 3 (above stacked barrels)": 46293,
    "G5 Building: Glass (first room)": 48190,
    "G5 Building: Glass 1 (2nd cloak guards room)": 48192,
    "G5 Building: Glass 2 (2nd cloak guards room)": 48193,
    "G5 Building: Door Glass 1 (1st door with glass)": 48156,
    "G5 Building: Door Glass 2 (1st door with glass)": 48157,
    "G5 Building: Door Glass 1 (2nd door with glass)": 48164,
    "G5 Building: Door Glass 2 (2nd door with glass)": 48165,
    "G5 Building: Door Glass 1 (3rd door with glass)": 48162,
    "G5 Building: Door Glass 2 (3rd door with glass)": 48163,
    "G5 Building: Door Glass 1 (4th door with glass)": 48166,
    "G5 Building: Door Glass 2 (4th door with glass)": 48167,
    "G5 Building: Door Glass 1 (5th door with glass)": 48170,
    "G5 Building: Door Glass 2 (5th door with glass)": 48171,
    "G5 Building: Door Glass 1 (6th door with glass)": 48172,
    "G5 Building: Door Glass 2 (6th door with glass)": 48173,
    "G5 Building: Door Glass 1 (7th door with glass)": 48168,
    "G5 Building: Door Glass 2 (7th door with glass)": 48169,
    "G5 Building: Door Glass 1 (8th door with glass)": 48179,
    "G5 Building: Door Glass 2 (8th door with glass)": 48180,
    "Rescue/Escape/Maian SOS: Glass on door 1": 50646,
    "Rescue/Escape/Maian SOS: Glass on door 2": 50649,
    "Rescue/Escape/Maian SOS: Glass on medlab door": 50680,
    "Rescue/Maian SOS: Glass 1 (in medlab)": 51078,
    "Rescue/Maian SOS: Glass 2 (in medlab)": 51079,
    "Rescue/Maian SOS: Glass 3 (in medlab)": 51080,
    "Maian SOS: Glass 1 (first room)": 51081,
    "Maian SOS: Glass 2 (first room)": 51082,
    "Maian SOS: Glass 3 (first room)": 51083,
    "A51 Escape: Glass (near locked medical containment door)": 51084,
    "A51 Escape: Glass on door (locked medical containment door)": 50612,
    "Air Base: Window (suitcase room)": 52491,
    "Air Base: Window (near security monitor)": 52494,
    "Air Base: Window (near escalator)": 52500,
    "Air Base: Window 1 (next to flight plans room)": 52495,
    "Air Base: Window 2 (next to flight plans room)": 52498,
    "Air Base: Window (in front of plane)": 52501,
    "Air Base: Window 1 (near flight plans)": 52496,
    "Air Base: Window 2 (near flight plans)": 52497,
    "Pelagic II: Glass on Door (1st door)": 54244,
    "Pelagic II: Glass on Door (2nd door)": 54271,
    "Pelagic II: Glass on Door (3rd door)": 54243,
    "Pelagic II: Glass on Door (4th door)": 54272,
    "Pelagic II: Glass on Door (5th door)": 54273,
    "Pelagic II: Glass on Door (6th door)": 54270,
    "Pelagic II: Glass on Door (7th door)": 54268,
    "Pelagic II: Glass on Door (8th door)": 54267,
    "Pelagic II: Glass on Door (9th door)": 54269,
    "Pelagic II: Glass on Door (10th door)": 54248,
    "Pelagic II: Glass on Door (15th door)": 54276,
    "Pelagic II: Glass on Door (16th door)": 54275,
    "Pelagic II: Glass on Door (17th door)": 54277,
    "Pelagic II: Glass on Door (18th door)": 54280,
    "Pelagic II: Glass on Door (19th door)": 54281,
    "Pelagic II: Glass on Door (20th door)": 54284,
    "Pelagic II: Glass on Door (21th door)": 54283,
    "Pelagic II: Glass on Door (22nd door)": 54282,
    "Pelagic II: Glass on Door (23rd door)": 54279,
    "Pelagic II: Glass on Door (24th door)": 54247,
    "Pelagic II: Glass on Door (25th door)": 54278,
    "Pelagic II: Glass on Door (near the end)": 54255,
    "Pelagic II: Glass on Door (11th door)": 54253,
    "Pelagic II: Glass on Door (12th door)": 54260,
    "Pelagic II: Glass on Door (13th door)": 54261,
    "Pelagic II: Glass on Door (14th door)": 54254,
    "Pelagic II: Glass on Door 1 (lower floors)": 54242,
    "Pelagic II: Glass on Door 2 (lower floors)": 54265,
    "Pelagic II: Glass on Door 3 (lower floors)": 54264,
    "Pelagic II: Glass on Door 4 (lower floors)": 54262,
    "Pelagic II: Glass on Door 5 (lower floors)": 54263,
    "Pelagic II: Glass on Door 6 (lower floors)": 54241,
    "Pelagic II: Glass on Door 7 (lower floors)": 54240,
    "Pelagic II: Glass on Door 1 (near research tapes)": 54249,
    "Pelagic II: Glass on Door 2 (near research tapes)": 54250,
    "Deep Sea: Glass 1 (1st power node)": 56515,
    "Deep Sea: Glass 2 (1st power node)": 56516,
    "Deep Sea: Glass 3 (1st power node)": 56517,
    "Deep Sea: Glass 1 (2nd power node)": 56518,
    "Deep Sea: Glass 2 (2nd power node)": 56519,
    "Deep Sea: Glass 3 (2nd power node)": 56520,
    "Deep Sea: Glass 1 (3rd power node)": 56521,
    "Deep Sea: Glass 2 (3rd power node)": 56522,
    "Deep Sea: Glass 3 (3rd power node)": 56523,
    "Deep Sea: Glass 1 (4th power node)": 56524,
    "Deep Sea: Glass 2 (4th power node)": 56525,
    "Deep Sea: Glass 3 (4th power node)": 56526,
    "Deep Sea: Glass 1 (5th power node)": 56527,
    "Deep Sea: Glass 2 (5th power node)": 56528,
    "Deep Sea: Glass 3 (5th power node)": 56529,
    "Deep Sea: Glass 1 (6th power node)": 56530,
    "Deep Sea: Glass 2 (6th power node)": 56531,
    "Deep Sea: Glass 3 (6th power node)": 56532,
    "Deep Sea: Glass 4 (6th power node)": 56533,
    "Deep Sea: Glass 5 (6th power node)": 56534,
    "Deep Sea: Glass 6 (6th power node)": 56535,
    "Deep Sea: Glass 7 (6th power node)": 56536,
    "Deep Sea: Glass 8 (6th power node)": 56537,
    "Deep Sea: Glass 9 (6th power node)": 56538,
    "Deep Sea: Glass 10 (6th power node)": 56539,
    "Deep Sea: Glass 11 (6th power node)": 56540,
    "Deep Sea: Glass 12 (6th power node)": 56541,
    "Deep Sea: Glass 1 (7th power node)": 56542,
    "Deep Sea: Glass 2 (7th power node)": 56543,
    "Deep Sea: Glass 3 (7th power node)": 56544,
    "Deep Sea: Glass 4 (7th power node)": 56545,
    "Deep Sea: Glass 5 (7th power node)": 56546,
    "Deep Sea: Glass 6 (7th power node)": 56547,
    "Deep Sea: Glass 7 (7th power node)": 56548,
    "Deep Sea: Glass 8 (7th power node)": 56549,
    "Deep Sea: Glass 9 (7th power node)": 56550,
    "Deep Sea: Glass 10 (7th power node)": 56551,
    "Deep Sea: Glass 11 (7th power node)": 56552,
    "Deep Sea: Glass 12 (7th power node)": 56553,
    "Deep Sea: Glass 1 (8th power node)": 56554,
    "Deep Sea: Glass 2 (8th power node)": 56555,
    "Deep Sea: Glass 3 (8th power node)": 56556,
    "Deep Sea: Glass 4 (8th power node)": 56557,
    "Deep Sea: Glass 5 (8th power node)": 56558,
    "Deep Sea: Glass 6 (8th power node)": 56559,
    "Deep Sea: Glass 7 (8th power node)": 56560,
    "Deep Sea: Glass 8 (8th power node)": 56561,
    "Deep Sea: Glass 9 (8th power node)": 56562,
    "Deep Sea: Glass 10 (8th power node)": 56563,
    "Deep Sea: Glass 11 (8th power node)": 56564,
    "Deep Sea: Glass 12 (8th power node)": 56565,
    "Deep Sea: Glass 1 (9th power node)": 56566,
    "Deep Sea: Glass 2 (9th power node)": 56567,
    "Deep Sea: Glass 3 (9th power node)": 56568,
    "Deep Sea: Glass 4 (9th power node)": 56569,
    "Deep Sea: Glass 5 (9th power node)": 56570,
    "Deep Sea: Glass 6 (9th power node)": 56571,
    "Deep Sea: Glass 7 (9th power node)": 56572,
    "Deep Sea: Glass 8 (9th power node)": 56573,
    "Deep Sea: Glass 9 (9th power node)": 56574,
    "Deep Sea: Glass 10 (9th power node)": 56575,
    "Deep Sea: Glass 11 (9th power node)": 56576,
    "Deep Sea: Glass 12 (9th power node)": 56577,
    "Deep Sea: Glass 1 (10th power node)": 56578,
    "Deep Sea: Glass 2 (10th power node)": 56579,
    "Deep Sea: Glass 3 (10th power node)": 56580,
    "Deep Sea: Glass 4 (10th power node)": 56581,
    "Deep Sea: Glass 5 (10th power node)": 56582,
    "Deep Sea: Glass 6 (10th power node)": 56583,
    "Deep Sea: Glass 7 (10th power node)": 56584,
    "Deep Sea: Glass 8 (10th power node)": 56585,
    "Deep Sea: Glass 9 (10th power node)": 56586,
    "Deep Sea: Glass 10 (10th power node)": 56587,
    "Deep Sea: Glass 11 (10th power node)": 56588,
    "Deep Sea: Glass 12 (10th power node)": 56589,
    "Deep Sea: Glass 1 (11th power node)": 56590,
    "Deep Sea: Glass 2 (11th power node)": 56591,
    "Deep Sea: Glass 3 (11th power node)": 56592,
    "Deep Sea: Glass 4 (11th power node)": 56593,
    "Deep Sea: Glass 5 (11th power node)": 56594,
    "Deep Sea: Glass 6 (11th power node)": 56595,
    "Deep Sea: Glass 7 (11th power node)": 56596,
    "Deep Sea: Glass 8 (11th power node)": 56597,
    "Deep Sea: Glass 9 (11th power node)": 56598,
    "Deep Sea: Glass 10 (11th power node)": 56599,
    "Deep Sea: Glass 11 (11th power node)": 56600,
    "Deep Sea: Glass 12 (11th power node)": 56601,
    "Deep Sea: Glass 1 (12th power node)": 56602,
    "Deep Sea: Glass 2 (12th power node)": 56603,
    "Deep Sea: Glass 3 (12th power node)": 56604,
    "Deep Sea: Glass 4 (12th power node)": 56605,
    "Deep Sea: Glass 5 (12th power node)": 56606,
    "Deep Sea: Glass 6 (12th power node)": 56607,
    "Deep Sea: Glass 7 (12th power node)": 56608,
    "Deep Sea: Glass 8 (12th power node)": 56609,
    "Deep Sea: Glass 9 (12th power node)": 56610,
    "Deep Sea: Glass 10 (12th power node)": 56611,
    "Deep Sea: Glass 11 (12th power node)": 56612,
    "Deep Sea: Glass 12 (12th power node)": 56613,
    "CI Defense: 1F Glass Railing": 58465,
    "CI Defense: Basement Glass on Door 1": 58387,
    "CI Defense: Basement Glass on Door 2": 58388,
    "CI Defense: Basement Glass Railing 1": 58451,
    "CI Defense: Basement Glass Railing 2": 58439,
    "CI Defense: Basement Glass Railing 3": 58441,
    "CI Defense: Basement Glass Railing 4": 58440,
    "CI Defense: Basement Glass Railing 5": 58442,
    "CI Defense: Basement Glass Railing 6": 58443,
    "CI Defense: Basement Glass Railing 7": 58444,
    "CI Defense: Basement Glass Railing 8": 58447,
    "CI Defense: Basement Glass Railing 9": 58445,
    "CI Defense: Basement Glass Railing 10": 58446,
    "CI Defense: Basement Glass on Door 1 (2nd door)": 58360,
    "CI Defense: Basement Glass on Door 2 (2nd door)": 58361,
    "CI Defense: Basement Glass on Door 1 (3rd door)": 58362,
    "CI Defense: Basement Glass on Door 2 (3rd door)": 58363,
    "CI Defense: Basement Glass on Door 1 (4th door)": 58364,
    "CI Defense: Basement Glass on Door 2 (4th door)": 58365,
    "CI Defense: Basement Glass on Door 1 (5th door)": 58366,
    "CI Defense: Basement Glass on Door 2 (5th door)": 58367,
    "CI Defense: Basement Glass on Door 1 (6th door)": 58368,
    "CI Defense: Basement Glass on Door 2 (6th door)": 58369,
    "CI Defense: Basement Glass on Door 1 (7th door)": 58370,
    "CI Defense: Basement Glass on Door 2 (7th door)": 58371,
    "CI Defense: Basement Glass on Door 1 (8th door)": 58372,
    "CI Defense: Basement Glass on Door 2 (8th door)": 58373,
    "CI Defense: Basement Glass on Door 1 (9th door)": 58381,
    "CI Defense: Basement Glass on Door 2 (9th door)": 58382,
    "CI Defense: Basement Glass on Door 1 (10th door)": 58383,
    "CI Defense: Basement Glass on Door 2 (10th door)": 58384,
    "CI Defense: Basement Glass on Door 1 (11th door)": 58376,
    "CI Defense: Basement Glass on Door 2 (11th door)": 58377,
    "CI Defense: Basement Glass on Door 1 (12th door)": 58374,
    "CI Defense: Basement Glass on Door 2 (12th door)": 58375,
    "CI Defense: Basement Glass on Door 1 (13th door)": 58379,
    "CI Defense: Basement Glass on Door 2 (13th door)": 58380,
    "CI Defense: Firing Range Glass 1": 58464,
    "CI Defense: Firing Range Glass 2": 58463,
    "CI Defense: Firing Range Glass 3": 58458,
    "CI Defense: Firing Range Glass 4": 58457,
    "CI Defense: Firing Range Glass 5": 58456,
    "CI Defense: Firing Range Glass 6": 58460,
    "CI Defense: Firing Range Glass 7": 58461,
    "CI Defense: Firing Range Glass 8": 58459,
    "CI Defense: Firing Range RC-P120 Glass": 58462,
    "CI Defense: Firing Range Ceiling Glass 1": 58420,
    "CI Defense: Firing Range Ceiling Glass 2": 58421,
    "CI Defense: Firing Range Ceiling Glass 3": 58423,
    "CI Defense: Firing Range Ceiling Glass 4": 58422,
    "CI Defense: Device Lab Glass 1": 58418,
    "CI Defense: Device Lab Glass 2": 58419,
    "CI Defense: Info Room Glass 1": 58416,
    "CI Defense: Info Room Glass 2": 58417,
    "CI Defense: Joanna's Office Glass 1": 58412,
    "CI Defense: Joanna's Office Glass 2": 58413,
    "CI Defense: Carrington's Office Glass 1": 58414,
    "CI Defense: Carrington's Office Glass 2": 58415,
    "Attack Ship: Engine System Glass 1": 60413,
    "Attack Ship: Engine System Glass 2": 60414,
    "Attack Ship: Engine System Glass 3": 60415,
    "Attack Ship: Engine System Glass 4": 60416,
    "Attack Ship: Engine System Glass 5": 60417,
    "Attack Ship: Engine System Glass 6": 60418,
    "Grid: Floor Glass 1": 62000,
    "Grid: Floor Glass 2": 62001,
    "Grid: Floor Glass 3": 62002,
    "Grid: Floor Glass 4": 62003,
    "Grid: Floor Glass 5": 62004,
    "Grid: Floor Glass 6": 62005,
    "Grid: Floor Glass 7": 62006,
    "Grid: Floor Glass 8": 62007,
    "Grid: Floor Glass 9": 62008,
    "Grid: Glass 1": 62208,
    "Grid: Glass 2": 62209,
    "Grid: Glass 3": 62210,
    "Grid: Glass 4": 62211,
    "Grid: Glass 5": 62212,
    "Grid: Glass 6": 62213,
    "Grid: Glass 7": 62214,
    "Grid: Glass 8": 62215,
    "Grid: Glass 9": 62216,
    "Grid: Glass 10": 62217,
    "Area 52: Glass 1": 62070,
    "Area 52: Glass 2": 62071,
    "Area 52: Glass 3": 62072,
    "Area 52: Glass 4": 62073,
    "Area 52: Glass 5": 62074,
    "Area 52: Glass 6": 62075,
    "Area 52: Glass 7": 62076,
    "Area 52: Glass 8": 62077,
    "Challenge 1: Falcon 2": 64002,
    "Challenge 1: CMP150": 64010,
    "Challenge 1: Sniper Rifle": 64021,
    "Challenge 1: DY357 Magnum": 64008,
    "Challenge 1: Dragon": 64015,
    "Challenge 2: Combat Knife": 64126,
    "Challenge 2: Falcon 2": 64102,
    "Challenge 2: Cyclone": 64111,
    "Challenge 2: Dragon": 64115,
    "Challenge 2: Rocket Launcher": 64124,
    "Challenge 3: MagSec 4": 64205,
    "Challenge 3: CMP150": 64210,
    "Challenge 3: Timed Mine": 64232,
    "Challenge 3: Dragon": 64215,
    "Challenge 3: AR34": 64217,
    "Challenge 4: MagSec 4": 64305,
    "Challenge 4: CMP150": 64310,
    "Challenge 4: Dragon": 64315,
    "Challenge 4: K7 Avenger": 64316,
    "Challenge 4: Shield": 64391,
    "Challenge 5: Cyclone": 64411,
    "Challenge 5: Grenade": 64430,
    "Challenge 5: AR34": 64417,
    "Challenge 5: FarSight XR-20": 64422,
    "Challenge 5: Shield": 64491,
    "Challenge 6: CMP150": 64510,
    "Challenge 6: DY357 Magnum": 64508,
    "Challenge 6: Shotgun": 64519,
    "Challenge 6: K7 Avenger": 64516,
    "Challenge 6: Shield": 64591,
    "Challenge 6: Briefcase": 64587,
    "Challenge 7: Falcon 2 (Silencer)": 64603,
    "Challenge 7: MagSec 4": 64605,
    "Challenge 7: Cyclone": 64611,
    "Challenge 7: Grenade": 64630,
    "Challenge 7: Shield": 64691,
    "Challenge 8: MagSec 4": 64705,
    "Challenge 8: K7 Avenger": 64716,
    "Challenge 8: Shotgun": 64719,
    "Challenge 8: SuperDragon": 64718,
    "Challenge 8: Shield": 64791,
    "Challenge 8: Briefcase": 64787,
    "Challenge 9: Falcon 2": 64802,
    "Challenge 9: DY357 Magnum": 64808,
    "Challenge 9: Timed Mine": 64832,
    "Challenge 9: Laptop Gun": 64814,
    "Challenge 9: FarSight XR-20": 64822,
    "Challenge 10: CMP150": 64910,
    "Challenge 10: Cyclone": 64911,
    "Challenge 10: Remote Mine": 64934,
    "Challenge 10: AR34": 64917,
    "Challenge 10: Shield": 64991,
    "Challenge 10: Data Uplink": 64954,
    "Challenge 11: MagSec 4": 65005,
    "Challenge 11: Tranquilizer": 65028,
    "Challenge 11: Shotgun": 65019,
    "Challenge 11: K7 Avenger": 65016,
    "Challenge 11: Shield": 65091,
    "Challenge 12: Falcon 2 (Scope)": 65104,
    "Challenge 12: Sniper Rifle": 65121,
    "Challenge 12: Shotgun": 65119,
    "Challenge 12: SuperDragon": 65118,
    "Challenge 12: Shield": 65191,
    "Challenge 13: Falcon 2 (Silencer)": 65203,
    "Challenge 13: Tranquilizer": 65228,
    "Challenge 13: Laptop Gun": 65214,
    "Challenge 13: Grenade": 65230,
    "Challenge 13: Reaper": 65220,
    "Challenge 14: Cyclone": 65311,
    "Challenge 14: SuperDragon": 65318,
    "Challenge 14: K7 Avenger": 65316,
    "Challenge 14: FarSight XR-20": 65322,
    "Challenge 14: Cloaking Device": 65349,
    "Challenge 14: Briefcase": 65387,
    "Challenge 15: MagSec 4": 65405,
    "Challenge 15: Dragon": 65415,
    "Challenge 15: Shotgun": 65419,
    "Challenge 15: Devastator": 65423,
    "Challenge 15: Shield": 65491,
    "Challenge 15: Briefcase": 65487,
    "Challenge 16: Falcon 2": 65502,
    "Challenge 16: K7 Avenger": 65516,
    "Challenge 16: SuperDragon": 65518,
    "Challenge 16: Proximity Mine": 65533,
    "Challenge 16: Shield": 65591,
    "Challenge 17: DY357 Magnum": 65608,
    "Challenge 17: AR34": 65617,
    "Challenge 17: Reaper": 65620,
    "Challenge 17: Slayer": 65625,
    "Challenge 17: Shield": 65691,
    "Challenge 18: Falcon 2": 65702,
    "Challenge 18: Phoenix": 65707,
    "Challenge 18: Tranquilizer": 65728,
    "Challenge 18: Laptop Gun": 65714,
    "Challenge 18: Shield": 65791,
    "Challenge 18: Cloaking Device": 65749,
    "Challenge 19: CMP150": 65810,
    "Challenge 19: Shotgun": 65819,
    "Challenge 19: Rocket Launcher": 65824,
    "Challenge 19: FarSight XR-20": 65822,
    "Challenge 19: Shield": 65891,
    "Challenge 19: Combat Boost": 65835,
    "Challenge 20: Mauler": 65906,
    "Challenge 20: Falcon 2": 65902,
    "Challenge 20: MagSec 4": 65905,
    "Challenge 20: DY357 Magnum": 65908,
    "Challenge 20: Shield": 65991,
    "Challenge 21: Mauler": 66006,
    "Challenge 21: Reaper": 66020,
    "Challenge 21: Shotgun": 66019,
    "Challenge 21: Callisto NTG": 66012,
    "Challenge 21: Cloaking Device": 66049,
    "Challenge 21: Data Uplink": 66054,
    "Challenge 22: Falcon 2": 66102,
    "Challenge 22: Sniper Rifle": 66121,
    "Challenge 22: Crossbow": 66127,
    "Challenge 22: K7 Avenger": 66116,
    "Challenge 22: Shield": 66191,
    "Challenge 22: Briefcase": 66187,
    "Challenge 23: MagSec 4": 66205,
    "Challenge 23: Grenade": 66230,
    "Challenge 23: Laptop Gun": 66214,
    "Challenge 23: RC-P120": 66213,
    "Challenge 23: Shield": 66291,
    "Challenge 23: Combat Boost": 66235,
    "Challenge 24: CMP150": 66310,
    "Challenge 24: Tranquilizer": 66328,
    "Challenge 24: Devastator": 66323,
    "Challenge 24: SuperDragon": 66318,
    "Challenge 24: DY357-LX": 66309,
    "Challenge 24: Briefcase": 66387,
    "Challenge 25: Mauler": 66406,
    "Challenge 25: N-Bomb": 66431,
    "Challenge 25: K7 Avenger": 66416,
    "Challenge 25: FarSight XR-20": 66422,
    "Challenge 25: Cloaking Device": 66449,
    "Challenge 26: Falcon 2": 66502,
    "Challenge 26: Mauler": 66506,
    "Challenge 26: Cyclone": 66511,
    "Challenge 26: Laptop Gun": 66514,
    "Challenge 26: Reaper": 66520,
    "Challenge 27: Falcon 2": 66602,
    "Challenge 27: MagSec 4": 66605,
    "Challenge 27: CMP150": 66610,
    "Challenge 27: Rocket Launcher": 66624,
    "Challenge 27: Shield": 66691,
    "Challenge 27: Data Uplink": 66654,
    "Challenge 28: Falcon 2": 66702,
    "Challenge 28: Falcon 2 (Silencer)": 66703,
    "Challenge 28: DY357 Magnum": 66708,
    "Challenge 28: AR34": 66717,
    "Challenge 28: Shotgun": 66719,
    "Challenge 28: Briefcase": 66787,
    "Challenge 29: Falcon 2": 66802,
    "Challenge 29: Cyclone": 66811,
    "Challenge 29: DY357 Magnum": 66808,
    "Challenge 29: CMP150": 66810,
    "Challenge 29: Dragon": 66815,
    "Challenge 30: Falcon 2": 66902,
    "Challenge 30: Falcon 2 (Scope)": 66904,
    "Challenge 30: MagSec 4": 66905,
    "Challenge 30: Mauler": 66906,
    "Challenge 30: DY357 Magnum": 66908,
}

class PerfectDarkLocation(Location):
    game = "Perfect Dark"


def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


def create_all_locations(world: PerfectDarkWorld) -> None:
    create_regular_locations(world)


def create_regular_locations(world: PerfectDarkWorld) -> None:
    carrington_institute = world.get_region("Carrington Institute")
    defection = world.get_region("Defection")
    investigation = world.get_region("Investigation")
    extraction = world.get_region("Extraction")
    villa = world.get_region("Carrington Villa")
    chicago = world.get_region("Chicago")
    g5_building = world.get_region("G5 Building")
    infiltration = world.get_region("Infiltration")
    rescue = world.get_region("Rescue")
    escape = world.get_region("Escape")
    air_base = world.get_region("Air Base")
    air_force_one = world.get_region("Air Force One")
    crash_site = world.get_region("Crash Site")
    pelagic = world.get_region("Pelagic II")
    deep_sea = world.get_region("Deep Sea")
    institute_defense = world.get_region("Carrington Institute Defense")
    attack_ship = world.get_region("Attack Ship")
    skedar_ruins = world.get_region("Skedar Ruins")
    mbr = world.get_region("Mr. Blonde's Revenge")
    maian_sos = world.get_region("Maian SOS")
    war = world.get_region("War!")
    duel = world.get_region("The Duel")
    dd_central = world.get_region("dataDyne Central")
    inner_a51 = world.get_region("Inner Area 51")

    institute_locations_list = []
    defection_locations_list = []
    investigation_locations_list = []
    extraction_locations_list = []
    villa_locations_list = []
    chicago_locations_list = []
    g5_locations_list = []
    infiltration_locations_list = []
    rescue_locations_list = []
    escape_locations_list = []
    airbase_locations_list = []
    afo_locations_list = []
    crashsite_locations_list = []
    pelagic_locations_list = []
    deepsea_locations_list = []
    defense_locations_list = []
    attackship_locations_list = []
    skedarruins_locations_list = []
    mbr_locations_list = []
    maiansos_locations_list = []
    war_locations_list = []
    duel_locations_list = []
    dd_central_locations_list = []
    inner_a51_locations_list = []
    

    # Missions
    if "Agent" in world.options.difficulties:
        defection_locations_list.append("dD Defection (Agent): Gain entrance to laboratory")
        defection_locations_list.append("Complete: dD Defection (Agent)")

        investigation_locations_list.append("dD Investigation (Agent): Holograph radioactive isotope")
        investigation_locations_list.append("dD Investigation (Agent): Locate Dr. Caroll")
        investigation_locations_list.append("Complete: dD Investigation (Agent)")

        extraction_locations_list.append("dD Extraction (Agent): Access foyer elevator")
        extraction_locations_list.append("dD Extraction (Agent): Defeat Cassandra's bodyguards")
        extraction_locations_list.append("dD Extraction (Agent): Rendezvous at helipad")
        extraction_locations_list.append("Complete: dD Extraction (Agent)")

        villa_locations_list.append("Carrington Villa (Agent): Save the negotiator")
        villa_locations_list.append("Carrington Villa (Agent): Activate wind generator")
        villa_locations_list.append("Carrington Villa (Agent): Rescue Carrington")
        villa_locations_list.append("Complete: Carrington Villa (Agent)")

        chicago_locations_list.append("Chicago (Agent): Retrieve drop point equipment")
        chicago_locations_list.append("Chicago (Agent): Create vehicular diversion")
        chicago_locations_list.append("Chicago (Agent): Gain entry to G5 Building")
        chicago_locations_list.append("Complete: Chicago (Agent)")

        g5_locations_list.append("G5 Building (Agent): Holograph meeting conspirators")
        g5_locations_list.append("G5 Building (Agent): Retrieve Dr. Caroll backup from safe")
        g5_locations_list.append("G5 Building (Agent): Exit building")
        g5_locations_list.append("Complete: G5 Building (Agent)")

        infiltration_locations_list.append("A51 Infiltration (Agent): Shut down air intercept radar")
        infiltration_locations_list.append("A51 Infiltration (Agent): Gain access to hangar lift")
        infiltration_locations_list.append("A51 Infiltration (Agent): Make contact with CI spy")
        infiltration_locations_list.append("Complete: A51 Infiltration (Agent)")

        rescue_locations_list.append("A51 Rescue (Agent): Obtain and use lab technician disguise")
        rescue_locations_list.append("A51 Rescue (Agent): Gain access to autopsy lab")
        rescue_locations_list.append("A51 Rescue (Agent): Rescue the crash Survivor")
        rescue_locations_list.append("Complete: A51 Rescue (Agent)")

        escape_locations_list.append("A51 Escape (Agent): Rendezvous with CI spy")
        escape_locations_list.append("A51 Escape (Agent): Locate secret hangar")
        escape_locations_list.append("A51 Escape (Agent): Escape from Area 51")
        escape_locations_list.append("Complete: A51 Escape (Agent)")

        airbase_locations_list.append("Air Base (Agent): Obtain disguise and enter base")
        airbase_locations_list.append("Air Base (Agent): Subvert security monitoring system")
        airbase_locations_list.append("Air Base (Agent): Board Air Force One")
        airbase_locations_list.append("Complete: Air Base (Agent)")

        afo_locations_list.append("Air Force One (Agent): Locate President")
        afo_locations_list.append("Air Force One (Agent): Get President to escape capsule")
        afo_locations_list.append("Air Force One (Agent): Detach UFO from Air Force One")
        afo_locations_list.append("Complete: Air Force One (Agent)")

        crashsite_locations_list.append("Crash Site (Agent): Activate distress beacon")
        crashsite_locations_list.append("Crash Site (Agent): Retire Presidential clone")
        crashsite_locations_list.append("Crash Site (Agent): Locate and rescue President")
        crashsite_locations_list.append("Complete: Crash Site (Agent)")

        pelagic_locations_list.append("Pelagic II (Agent): Disable primary power source")
        pelagic_locations_list.append("Pelagic II (Agent): Deactivate GPS and autopilot")
        pelagic_locations_list.append("Pelagic II (Agent): Rendezvous and escape with Elvis")
        pelagic_locations_list.append("Complete: Pelagic II (Agent)")

        deepsea_locations_list.append("Deep Sea (Agent): Reactivate teleportals")
        deepsea_locations_list.append("Deep Sea (Agent): Disable Cetan megaweapon")
        deepsea_locations_list.append("Deep Sea (Agent): Escape from Cetan ship")
        deepsea_locations_list.append("Complete: Deep Sea (Agent)")

        defense_locations_list.append("CI Defense (Agent): Release hostages")
        defense_locations_list.append("CI Defense (Agent): Retrieve experimental weapon")
        defense_locations_list.append("CI Defense (Agent): Deactivate bomb")
        defense_locations_list.append("Complete: CI Defense (Agent)")

        attackship_locations_list.append("Attack Ship (Agent): Disable shield system")
        attackship_locations_list.append("Attack Ship (Agent): Access navigational systems")
        attackship_locations_list.append("Attack Ship (Agent): Gain control of bridge")
        attackship_locations_list.append("Complete: Attack Ship (Agent)")

        skedarruins_locations_list.append("Skedar Ruins (Agent): Identify temple targets")
        skedarruins_locations_list.append("Skedar Ruins (Agent): Activate bridge")
        skedarruins_locations_list.append("Skedar Ruins (Agent): Assassinate Skedar leader")
        skedarruins_locations_list.append("Complete: Skedar Ruins (Agent)")

        mbr_locations_list.append("Mr. Blonde's Revenge (Agent): Locate and escort Cassandra to helipad")
        mbr_locations_list.append("Complete: Mr. Blonde's Revenge (Agent)")

        maiansos_locations_list.append("Maian SOS (Agent): Activate distress signal")
        maiansos_locations_list.append("Complete: Maian SOS (Agent)")
    
        war_locations_list.append("WAR! (Agent): Kill Skedar King")
        war_locations_list.append("Complete: WAR! (Agent)")
    
        duel_locations_list.append("The Duel (Agent): Defeat dataDyne guard")
        duel_locations_list.append("Complete: The Duel (Agent)")

        if world.options.alternate_exits.value == AlternateExits.option_one:
            if (("Special Agent" in world.options.difficulties or "Perfect Agent" in world.options.difficulties)
                    or world.options.weapon_progression.value >= WeaponProgression.option_all_guns):
                g5_item = world.random.choice(["Complete G5 Building (Agent): Bottom Exit", "Complete G5 Building (Agent): Upper Exit"])
                g5_locations_list.append(g5_item)

            escape_item = world.random.choice(["Complete A51 Escape (Agent): UFO Escape", "Complete A51 Escape (Agent): Alternate Escape"])
            escape_locations_list.append(escape_item)

            air_base_item = world.random.choice(["Complete Air Base (Agent): Shuttle Exit", "Complete Air Base (Agent): Ladder Exit"])
            airbase_locations_list.append(air_base_item)
            
        elif world.options.alternate_exits.value == AlternateExits.option_all:
            if (("Special Agent" in world.options.difficulties or "Perfect Agent" in world.options.difficulties)
                    or world.options.weapon_progression.value >= WeaponProgression.option_all_guns):
                g5_locations_list.append("Complete G5 Building (Agent): Bottom Exit")
                g5_locations_list.append("Complete G5 Building (Agent): Upper Exit")

            escape_locations_list.append("Complete A51 Escape (Agent): UFO Escape")
            escape_locations_list.append("Complete A51 Escape (Agent): Alternate Escape")

            airbase_locations_list.append("Complete Air Base (Agent): Shuttle Exit")
            airbase_locations_list.append("Complete Air Base (Agent): Ladder Exit")


    if "Special Agent" in world.options.difficulties:
        defection_locations_list.append("dD Defection (Special Agent): Disable internal security hub")
        defection_locations_list.append("dD Defection (Special Agent): Obtain keycode necklace")
        defection_locations_list.append("dD Defection (Special Agent): Disable external comms hub")
        defection_locations_list.append("dD Defection (Special Agent): Gain entrance to laboratory")
        defection_locations_list.append("Complete: dD Defection (Special Agent)")

        investigation_locations_list.append("dD Investigation (Special Agent): Holograph radioactive isotope")
        investigation_locations_list.append("dD Investigation (Special Agent): Start security maintenance cycle")
        investigation_locations_list.append("dD Investigation (Special Agent): Shut down experiments")
        investigation_locations_list.append("dD Investigation (Special Agent): Locate Dr. Caroll")
        investigation_locations_list.append("Complete: dD Investigation (Special Agent)")

        extraction_locations_list.append("dD Extraction (Special Agent): Access foyer elevator")
        extraction_locations_list.append("dD Extraction (Special Agent): Destroy dataDyne hovercopter")
        extraction_locations_list.append("dD Extraction (Special Agent): Defeat Cassandra's bodyguards")
        extraction_locations_list.append("dD Extraction (Special Agent): Rendezvous at helipad")
        extraction_locations_list.append("Complete: dD Extraction (Special Agent)")

        villa_locations_list.append("Carrington Villa (Special Agent): Save the negotiator")
        villa_locations_list.append("Carrington Villa (Special Agent): Eliminate rooftop snipers")
        villa_locations_list.append("Carrington Villa (Special Agent): Activate wind generator")
        villa_locations_list.append("Carrington Villa (Special Agent): Rescue Carrington")
        villa_locations_list.append("Complete: Carrington Villa (Special Agent)")

        chicago_locations_list.append("Chicago (Special Agent): Retrieve drop point equipment")
        chicago_locations_list.append("Chicago (Special Agent): Prepare escape point")
        chicago_locations_list.append("Chicago (Special Agent): Create vehicular diversion")
        chicago_locations_list.append("Chicago (Special Agent): Gain entry to G5 Building")
        chicago_locations_list.append("Complete: Chicago (Special Agent)")

        g5_locations_list.append("G5 Building (Special Agent): Deactivate laser grid systems")
        g5_locations_list.append("G5 Building (Special Agent): Holograph meeting conspirators")
        g5_locations_list.append("G5 Building (Special Agent): Retrieve Dr. Caroll backup from safe")
        g5_locations_list.append("G5 Building (Special Agent): Exit building")
        g5_locations_list.append("Complete: G5 Building (Special Agent)")

        infiltration_locations_list.append("A51 Infiltration (Special Agent): Shut down air intercept radar")
        infiltration_locations_list.append("A51 Infiltration (Special Agent): Plant comms device on antenna")
        infiltration_locations_list.append("A51 Infiltration (Special Agent): Gain access to hangar lift")
        infiltration_locations_list.append("A51 Infiltration (Special Agent): Make contact with CI spy")
        infiltration_locations_list.append("Complete: A51 Infiltration (Special Agent)")

        rescue_locations_list.append("A51 Rescue (Special Agent): Locate conspiracy evidence")
        rescue_locations_list.append("A51 Rescue (Special Agent): Obtain and use lab technician disguise")
        rescue_locations_list.append("A51 Rescue (Special Agent): Gain access to autospy lab")
        rescue_locations_list.append("A51 Rescue (Special Agent): Rescue the crash Survivor")
        rescue_locations_list.append("Complete: A51 Rescue (Special Agent)")

        escape_locations_list.append("A51 Escape (Special Agent): Rendezvous with CI spy")
        escape_locations_list.append("A51 Escape (Special Agent): Locate secret hangar")
        escape_locations_list.append("A51 Escape (Special Agent): Revive Maian Bodyguard")
        escape_locations_list.append("A51 Escape (Special Agent): Escape from Area 51")
        escape_locations_list.append("Complete: A51 Escape (Special Agent)")

        airbase_locations_list.append("Air Base (Special Agent): Obtain disguise and enter base")
        airbase_locations_list.append("Air Base (Special Agent): Check in equipment")
        airbase_locations_list.append("Air Base (Special Agent): Subvert security monitoring system")
        airbase_locations_list.append("Air Base (Special Agent): Board Air Force One")
        airbase_locations_list.append("Complete: Air Base (Special Agent)")

        afo_locations_list.append("Air Force One (Special Agent): Locate and retrieve equipment")
        afo_locations_list.append("Air Force One (Special Agent): Locate President")
        afo_locations_list.append("Air Force One (Special Agent): Get President to escape capsule")
        afo_locations_list.append("Air Force One (Special Agent): Detach UFO from Air Force One")
        afo_locations_list.append("Complete: Air Force One (Special Agent)")

        crashsite_locations_list.append("Crash Site (Special Agent): Retrieve Presidential medical scanner")
        crashsite_locations_list.append("Crash Site (Special Agent): Activate distress beacon")
        crashsite_locations_list.append("Crash Site (Special Agent): Retire Presidential clone")
        crashsite_locations_list.append("Crash Site (Special Agent): Locate and rescue President")
        crashsite_locations_list.append("Complete: Crash Site (Special Agent)")

        pelagic_locations_list.append("Pelagic II (Special Agent): Disable primary power source")
        pelagic_locations_list.append("Pelagic II (Special Agent): Deactivate GPS and autopilot")
        pelagic_locations_list.append("Pelagic II (Special Agent): Activate Moon Pool lift")
        pelagic_locations_list.append("Pelagic II (Special Agent): Rendezvous and escape with Elvis")
        pelagic_locations_list.append("Complete: Pelagic II (Special Agent)")

        deepsea_locations_list.append("Deep Sea (Special Agent): Reactivate teleportals")
        deepsea_locations_list.append("Deep Sea (Special Agent): Disable Cetan megaweapon")
        deepsea_locations_list.append("Deep Sea (Special Agent): Secure control room")
        deepsea_locations_list.append("Deep Sea (Special Agent): Escape from Cetan ship")
        deepsea_locations_list.append("Complete: Deep Sea (Special Agent)")

        defense_locations_list.append("CI Defense (Special Agent): Reactivate automatic defenses")
        defense_locations_list.append("CI Defense (Special Agent): Release hostages")
        defense_locations_list.append("CI Defense (Special Agent): Retrieve experimental weapon")
        defense_locations_list.append("CI Defense (Special Agent): Deactivate bomb")
        defense_locations_list.append("Complete: CI Defense (Special Agent)")

        attackship_locations_list.append("Attack Ship (Special Agent): Disable shield system")
        attackship_locations_list.append("Attack Ship (Special Agent): Access navigational systems")
        attackship_locations_list.append("Attack Ship (Special Agent): Sabotage engine systems")
        attackship_locations_list.append("Attack Ship (Special Agent): Gain control of bridge")
        attackship_locations_list.append("Complete: Attack Ship (Special Agent)")

        skedarruins_locations_list.append("Skedar Ruins (Special Agent): Identify temple targets")
        skedarruins_locations_list.append("Skedar Ruins (Special Agent): Activate bridge")
        skedarruins_locations_list.append("Skedar Ruins (Special Agent): Gain access to Inner Sanctum")
        skedarruins_locations_list.append("Skedar Ruins (Special Agent): Assassinate Skedar leader")
        skedarruins_locations_list.append("Complete: Skedar Ruins (Special Agent)")

        mbr_locations_list.append("Mr. Blonde's Revenge (Special Agent): Plant explosive device in lab lift")
        mbr_locations_list.append("Mr. Blonde's Revenge (Special Agent): Locate and escort Cassandra to helipad")
        mbr_locations_list.append("Complete: Mr. Blonde's Revenge (Special Agent)")

        maiansos_locations_list.append("Maian SOS (Special Agent): Sabotage enemy medical experiment")
        maiansos_locations_list.append("Maian SOS (Special Agent): Activate distress signal")
        maiansos_locations_list.append("Complete: Maian SOS (Special Agent)")

        war_locations_list.append("WAR! (Special Agent): Kill Skedar King")
        war_locations_list.append("WAR! (Special Agent): Kill Skedar King 2")
        war_locations_list.append("Complete: WAR! (Special Agent)")

        duel_locations_list.append("The Duel (Special Agent): Defeat dataDyne guard")
        duel_locations_list.append("The Duel (Special Agent): Defeat Jonathan Dark")
        duel_locations_list.append("Complete: The Duel (Special Agent)")

        if world.options.alternate_exits.value == AlternateExits.option_one:
            g5_item = world.random.choice(["Complete G5 Building (Special Agent): Bottom Exit", "Complete G5 Building (Special Agent): Upper Exit"])
            g5_locations_list.append(g5_item)

            escape_item = world.random.choice(["Complete A51 Escape (Special Agent): UFO Escape", "Complete A51 Escape (Special Agent): Alternate Escape"])
            escape_locations_list.append(escape_item)

            air_base_item = world.random.choice(["Complete Air Base (Special Agent): Shuttle Exit", "Complete Air Base (Special Agent): Ladder Exit"])
            airbase_locations_list.append(air_base_item)
            
        elif world.options.alternate_exits.value == AlternateExits.option_all:
            g5_locations_list.append("Complete G5 Building (Special Agent): Bottom Exit")
            g5_locations_list.append("Complete G5 Building (Special Agent): Upper Exit")

            escape_locations_list.append("Complete A51 Escape (Special Agent): UFO Escape")
            escape_locations_list.append("Complete A51 Escape (Special Agent): Alternate Escape")

            airbase_locations_list.append("Complete Air Base (Special Agent): Shuttle Exit")
            airbase_locations_list.append("Complete Air Base (Special Agent): Ladder Exit")


    if "Perfect Agent" in world.options.difficulties:
        defection_locations_list.append("dD Defection (Perfect Agent): Disable internal security hub")
        defection_locations_list.append("dD Defection (Perfect Agent): Obtain keycode necklace")
        defection_locations_list.append("dD Defection (Perfect Agent): Download project files")
        defection_locations_list.append("dD Defection (Perfect Agent): Disable external comms hub")
        defection_locations_list.append("dD Defection (Perfect Agent): Gain entrance to laboratory")
        defection_locations_list.append("Complete: dD Defection (Perfect Agent)")

        investigation_locations_list.append("dD Investigation (Perfect Agent): Holograph radioactive isotope")
        investigation_locations_list.append("dD Investigation (Perfect Agent): Start security maintenance cycle")
        investigation_locations_list.append("dD Investigation (Perfect Agent): Shut down experiments")
        investigation_locations_list.append("dD Investigation (Perfect Agent): Obtain experimental technologies")
        investigation_locations_list.append("dD Investigation (Perfect Agent): Locate Dr. Caroll")
        investigation_locations_list.append("Complete: dD Investigation (Perfect Agent)")

        extraction_locations_list.append("dD Extraction (Perfect Agent): Access foyer elevator")
        extraction_locations_list.append("dD Extraction (Perfect Agent): Reactivate office elevator")
        extraction_locations_list.append("dD Extraction (Perfect Agent): Destroy dataDyne hovercopter")
        extraction_locations_list.append("dD Extraction (Perfect Agent): Defeat Cassandra's bodyguards")
        extraction_locations_list.append("dD Extraction (Perfect Agent): Rendezvous at helipad")
        extraction_locations_list.append("Complete: dD Extraction (Perfect Agent)")

        villa_locations_list.append("Carrington Villa (Perfect Agent): Eliminate rooftop snipers")
        villa_locations_list.append("Carrington Villa (Perfect Agent): Activate wind generator")
        villa_locations_list.append("Carrington Villa (Perfect Agent): Locate and eliminate dataDyne hackers")
        villa_locations_list.append("Carrington Villa (Perfect Agent): Capture dataDyne guard")
        villa_locations_list.append("Carrington Villa (Perfect Agent): Rescue Carrington")
        villa_locations_list.append("Complete: Carrington Villa (Perfect Agent)")

        chicago_locations_list.append("Chicago (Perfect Agent): Retrieve drop point equipment")
        chicago_locations_list.append("Chicago (Perfect Agent): Attach tracer to limousine")
        chicago_locations_list.append("Chicago (Perfect Agent): Prepare escape route")
        chicago_locations_list.append("Chicago (Perfect Agent): Create vehicular diversion")
        chicago_locations_list.append("Chicago (Perfect Agent): Gain entry to G5 Building")
        chicago_locations_list.append("Complete: Chicago (Perfect Agent)")

        g5_locations_list.append("G5 Building (Perfect Agent): Disable damping field generator")
        g5_locations_list.append("G5 Building (Perfect Agent): Deactivate laser grid systems")
        g5_locations_list.append("G5 Building (Perfect Agent): Holograph meeting conspirators")
        g5_locations_list.append("G5 Building (Perfect Agent): Retrieve Dr. Caroll backup from safe")
        g5_locations_list.append("G5 Building (Perfect Agent): Exit building")
        g5_locations_list.append("Complete: G5 Building (Perfect Agent)")

        infiltration_locations_list.append("A51 Infiltration (Perfect Agent): Shut down air intercept radar")
        infiltration_locations_list.append("A51 Infiltration (Perfect Agent): Plant comms device on antenna")
        infiltration_locations_list.append("A51 Infiltration (Perfect Agent): Disable all robot interceptors")
        infiltration_locations_list.append("A51 Infiltration (Perfect Agent): Gain access to hangar lift")
        infiltration_locations_list.append("A51 Infiltration (Perfect Agent): Make contact with CI spy")
        infiltration_locations_list.append("Complete: A51 Infiltration (Perfect Agent)")

        rescue_locations_list.append("A51 Rescue (Perfect Agent): Destroy computer records")
        rescue_locations_list.append("A51 Rescue (Perfect Agent): Locate conspiracy evidence")
        rescue_locations_list.append("A51 Rescue (Perfect Agent): Obtain and use lab technician disguise")
        rescue_locations_list.append("A51 Rescue (Perfect Agent): Gain access to autospy lab")
        rescue_locations_list.append("A51 Rescue (Perfect Agent): Rescue the crash Survivor")
        rescue_locations_list.append("Complete: A51 Rescue (Perfect Agent)")

        escape_locations_list.append("A51 Escape (Perfect Agent): Locate alien tech medpack")
        escape_locations_list.append("A51 Escape (Perfect Agent): Rendezvous with CI spy")
        escape_locations_list.append("A51 Escape (Perfect Agent): Locate secret hangar")
        escape_locations_list.append("A51 Escape (Perfect Agent): Revive Maian Bodyguard")
        escape_locations_list.append("A51 Escape (Perfect Agent): Escape from Area 51")
        escape_locations_list.append("Complete: A51 Escape (Perfect Agent)")

        airbase_locations_list.append("Air Base (Perfect Agent): Obtain disguise and enter base")
        airbase_locations_list.append("Air Base (Perfect Agent): Check in equipment")
        airbase_locations_list.append("Air Base (Perfect Agent): Subvert security monitoring system")
        airbase_locations_list.append("Air Base (Perfect Agent): Obtain flight plans from safe")
        airbase_locations_list.append("Air Base (Perfect Agent): Board Air Force One")
        airbase_locations_list.append("Complete: Air Base (Perfect Agent)")

        afo_locations_list.append("Air Force One (Perfect Agent): Locate and retrieve equipment")
        afo_locations_list.append("Air Force One (Perfect Agent): Locate President")
        afo_locations_list.append("Air Force One (Perfect Agent): Get President to escape capsule")
        afo_locations_list.append("Air Force One (Perfect Agent): Secure Air Force One flight path")
        afo_locations_list.append("Air Force One (Perfect Agent): Detach UFO from Air Force One")
        afo_locations_list.append("Complete: Air Force One (Perfect Agent)")

        crashsite_locations_list.append("Crash Site (Perfect Agent): Retrieve Presidential medical scanner")
        crashsite_locations_list.append("Crash Site (Perfect Agent): Activate distress beacon")
        crashsite_locations_list.append("Crash Site (Perfect Agent): Shut down enemy jamming device")
        crashsite_locations_list.append("Crash Site (Perfect Agent): Retire Presidential clone")
        crashsite_locations_list.append("Crash Site (Perfect Agent): Locate and rescue President")
        crashsite_locations_list.append("Complete: Crash Site (Perfect Agent)")

        pelagic_locations_list.append("Pelagic II (Perfect Agent): Disable primary power source")
        pelagic_locations_list.append("Pelagic II (Perfect Agent): Secure laboratories and research data")
        pelagic_locations_list.append("Pelagic II (Perfect Agent): Deactivate GPS and autopilot")
        pelagic_locations_list.append("Pelagic II (Perfect Agent): Activate Moon Pool lift")
        pelagic_locations_list.append("Pelagic II (Perfect Agent): Rendezvous and escape with Elvis")
        pelagic_locations_list.append("Complete: Pelagic II (Perfect Agent)")

        deepsea_locations_list.append("Deep Sea (Perfect Agent): Reactivate teleportals")
        deepsea_locations_list.append("Deep Sea (Perfect Agent): Disable Cetan megaweapon")
        deepsea_locations_list.append("Deep Sea (Perfect Agent): Secure control room")
        deepsea_locations_list.append("Deep Sea (Perfect Agent): Restore Dr. Caroll's personality")
        deepsea_locations_list.append("Deep Sea (Perfect Agent): Escape from Cetan ship")
        deepsea_locations_list.append("Complete: Deep Sea (Perfect Agent)")

        defense_locations_list.append("CI Defense (Perfect Agent): Reactivate automatic defenses")
        defense_locations_list.append("CI Defense (Perfect Agent): Release hostages")
        defense_locations_list.append("CI Defense (Perfect Agent): Retrieve experimental weapon")
        defense_locations_list.append("CI Defense (Perfect Agent): Destroy sensitive information")
        defense_locations_list.append("CI Defense (Perfect Agent): Deactivate bomb")
        defense_locations_list.append("Complete: CI Defense (Perfect Agent)")

        attackship_locations_list.append("Attack Ship (Perfect Agent): Disable shield system")
        attackship_locations_list.append("Attack Ship (Perfect Agent): Open hangar doors")
        attackship_locations_list.append("Attack Ship (Perfect Agent): Access navigational systems")
        attackship_locations_list.append("Attack Ship (Perfect Agent): Sabotage engine systems")
        attackship_locations_list.append("Attack Ship (Perfect Agent): Gain control of bridge")
        attackship_locations_list.append("Complete: Attack Ship (Perfect Agent)")

        skedarruins_locations_list.append("Skedar Ruins (Perfect Agent): Identify temple targets")
        skedarruins_locations_list.append("Skedar Ruins (Perfect Agent): Activate bridge")
        skedarruins_locations_list.append("Skedar Ruins (Perfect Agent): Gain access to Inner Sanctum")
        skedarruins_locations_list.append("Skedar Ruins (Perfect Agent): Destroy secret Skedar army")
        skedarruins_locations_list.append("Skedar Ruins (Perfect Agent): Assassinate Skedar leader")
        skedarruins_locations_list.append("Complete: Skedar Ruins (Perfect Agent)")

        mbr_locations_list.append("Mr. Blonde's Revenge (Perfect Agent): Plant explosive device in lab lift")
        mbr_locations_list.append("Mr. Blonde's Revenge (Perfect Agent): Eliminate dataDyne Captain")
        mbr_locations_list.append("Mr. Blonde's Revenge (Perfect Agent): Locate and escort Cassandra to helipad")
        mbr_locations_list.append("Complete: Mr. Blonde's Revenge (Perfect Agent)")

        maiansos_locations_list.append("Maian SOS (Perfect Agent): Sabotage enemy medical experiment")
        maiansos_locations_list.append("Maian SOS (Perfect Agent): Destroy captured Maian saucer")
        maiansos_locations_list.append("Maian SOS (Perfect Agent): Activate distress signal")
        maiansos_locations_list.append("Complete: Maian SOS (Perfect Agent)")

        war_locations_list.append("WAR! (Perfect Agent): Kill Skedar King")
        war_locations_list.append("WAR! (Perfect Agent): Kill Skedar King 2")
        war_locations_list.append("WAR! (Perfect Agent): Kill Skedar King 3")
        war_locations_list.append("Complete: WAR! (Perfect Agent)")

        duel_locations_list.append("The Duel (Perfect Agent): Defeat dataDyne guard")
        duel_locations_list.append("The Duel (Perfect Agent): Defeat Jonathan Dark")
        duel_locations_list.append("The Duel (Perfect Agent): Defeat Trent Easton")
        duel_locations_list.append("Complete: The Duel (Perfect Agent)")

        if world.options.alternate_exits.value == AlternateExits.option_one:
            g5_item = world.random.choice(["Complete G5 Building (Perfect Agent): Bottom Exit", "Complete G5 Building (Perfect Agent): Upper Exit"])
            g5_locations_list.append(g5_item)

            escape_item = world.random.choice(["Complete A51 Escape (Perfect Agent): UFO Escape", "Complete A51 Escape (Perfect Agent): Alternate Escape"])
            escape_locations_list.append(escape_item)

            air_base_item = world.random.choice(["Complete Air Base (Perfect Agent): Shuttle Exit", "Complete Air Base (Perfect Agent): Ladder Exit"])
            airbase_locations_list.append(air_base_item)
            
        elif world.options.alternate_exits.value == AlternateExits.option_all:
            g5_locations_list.append("Complete G5 Building (Perfect Agent): Bottom Exit")
            g5_locations_list.append("Complete G5 Building (Perfect Agent): Upper Exit")

            escape_locations_list.append("Complete A51 Escape (Perfect Agent): UFO Escape")
            escape_locations_list.append("Complete A51 Escape (Perfect Agent): Alternate Escape")

            airbase_locations_list.append("Complete Air Base (Perfect Agent): Shuttle Exit")
            airbase_locations_list.append("Complete Air Base (Perfect Agent): Ladder Exit")


    if (world.options.goal.value == Goal.option_complete_skedar_ruins
            and world.options.skedar_ruins_requirements.value >= SkedarRuinsRequirements.option_complete_missions):
        institute_locations_list.append("Collect All Stars")


    if has_challenges(world):
        for x in range(1, 31):
            challenge_location = f"Complete: Challenge {x}"
            institute_locations_list.append(challenge_location)

        institute_locations_list.append("Complete 1 Challenge: FarSight XR-20 Unlock")
        institute_locations_list.append("Complete 1 Challenge: Complex Unlock")
        institute_locations_list.append("Complete 1 Challenge: dataDyne Female Guard Unlock")

        institute_locations_list.append("Complete 2 Challenges: Shotgun Unlock")
        institute_locations_list.append("Complete 2 Challenges: Hold the Briefcase Unlock")
        institute_locations_list.append("Complete 2 Challenges: Office Suit and Office Casual Unlock")

        institute_locations_list.append("Complete 3 Challenges: Falcon 2 (Silencer) Unlock")
        institute_locations_list.append("Complete 3 Challenges: One-Hit Kills Unlock")
        institute_locations_list.append("Complete 3 Challenges: Warehouse Unlock")
    
        institute_locations_list.append("Complete 4 Challenges: SuperDragon Unlock")
        institute_locations_list.append("Complete 4 Challenges: Capture the Case Unlock")
        institute_locations_list.append("Complete 4 Challenges: Carrington Villa Outfits Unlock")

        institute_locations_list.append("Complete 5 Challenges: Laptop Gun Unlock")
        institute_locations_list.append("Complete 5 Challenges: Ravine Unlock")
        institute_locations_list.append("Complete 5 Challenges: Trent Unlock")
        institute_locations_list.append("Complete 5 Challenges: NSA Lackey Unlock")

        institute_locations_list.append("Complete 6 Challenges: Remote Mine Unlock")
        institute_locations_list.append("Complete 6 Challenges: Temple Unlock")
        institute_locations_list.append("Complete 6 Challenges: G5 Building Outfits Unlock")
        institute_locations_list.append("Complete 6 Challenges: Hacker Central Unlock")
    
        institute_locations_list.append("Complete 7 Challenges: Tranquilizer Unlock")
        institute_locations_list.append("Complete 7 Challenges: Hard Bot Difficulty Unlock")
        institute_locations_list.append("Complete 7 Challenges: Mr. Blonde Unlock")
        institute_locations_list.append("Complete 7 Challenges: 8 Bots and Dinner Jacket Outfits Unlock")

        institute_locations_list.append("Complete 8 Challenges: Falcon 2 (Scope) Unlock")
        institute_locations_list.append("Complete 8 Challenges: Slow Motion Unlock")
        institute_locations_list.append("Complete 8 Challenges: Joanna Trench Unlock")

        institute_locations_list.append("Complete 9 Challenges: Reaper Unlock")
        institute_locations_list.append("Complete 9 Challenges: G5 Building Unlock")
        institute_locations_list.append("Complete 9 Challenges: CIA Agent and FBI Agent Unlock")


        institute_locations_list.append("Complete 10 Challenges: Cloaking Device Unlock")
        institute_locations_list.append("Complete 10 Challenges: A51 Infiltration Outfits Unlock")


        institute_locations_list.append("Complete 11 Challenges: Devastator Unlock")
        institute_locations_list.append("Complete 11 Challenges: Grid Unlock")
        institute_locations_list.append("Complete 11 Challenges: Lab Technician Outfits Unlock")

        institute_locations_list.append("Complete 12 Challenges: Proximity Mine Unlock")
        institute_locations_list.append("Complete 12 Challenges: Perfect Bot Difficulty Unlock")
        institute_locations_list.append("Complete 12 Challenges: Felicity Unlock")
        institute_locations_list.append("Complete 12 Challenges: Biotechnician Unlock")
        institute_locations_list.append("Complete 12 Challenges: Pop a Cap Unlock")

        institute_locations_list.append("Complete 13 Challenges: Slayer Unlock")

        institute_locations_list.append("Complete 14 Challenges: Phoenix Unlock")
        institute_locations_list.append("Complete 14 Challenges: Villa Unlock")
        institute_locations_list.append("Complete 14 Challenges: Elvis and Maian Soldier Unlock")

        institute_locations_list.append("Complete 15 Challenges: Combat Boost Unlock")

        institute_locations_list.append("Complete 16 Challenges: Mauler Unlock")
        institute_locations_list.append("Complete 16 Challenges: Sewers Unlock")
        institute_locations_list.append("Complete 16 Challenges: Air Force One Outfits Unlock")

        institute_locations_list.append("Complete 17 Challenges: Callisto NTG Unlock")
        institute_locations_list.append("Complete 17 Challenges: Car Park Unlock")
        institute_locations_list.append("Complete 17 Challenges: Alaskan Guard Unlock")
        institute_locations_list.append("Complete 17 Challenges: Joanna Arctic Unlock")

        institute_locations_list.append("Complete 18 Challenges: Crossbow Unlock")
        institute_locations_list.append("Complete 18 Challenges: Base Unlock")
        institute_locations_list.append("Complete 18 Challenges: Formal Outfits and President Unlock")
        institute_locations_list.append("Complete 18 Challenges: Presidential Security Unlock")

        institute_locations_list.append("Complete 19 Challenges: RC-P120 Unlock")
        institute_locations_list.append("Complete 19 Challenges: President's Clone Unlock")
        institute_locations_list.append("Complete 19 Challenges: NSA Bodyguard Unlock")

        institute_locations_list.append("Complete 20 Challenges: DY357-LX Unlock")
        institute_locations_list.append("Complete 20 Challenges: Fortress Unlock")

        institute_locations_list.append("Complete 21 Challenges: N-Bomb Unlock")

        institute_locations_list.append("Complete 22 Challenges: Dark Bot Difficulty Unlock")
        institute_locations_list.append("Complete 22 Challenges: Ruins Unlock")

        institute_locations_list.append("Complete 24 Challenges: Pelagic II Outfits Unlock")

        # institute_locations_list.append("Complete Challenges: Unused First Unlock")
        # institute_locations_list.append("Complete Challenges: K7 Avenger Unlock")
        # institute_locations_list.append("Complete Challenges: X-Ray Scanner Unlock")
        # institute_locations_list.append("Complete Challenges: Shield Unlock")
        # institute_locations_list.append("Complete Challenges: Unused 1B Unlock")
        # institute_locations_list.append("Complete Challenges: King of the Hill Unlock")
        # institute_locations_list.append("Complete Challenges: Unused 22 Unlock")
        # institute_locations_list.append("Complete Challenges: Unused 2F Unlock")
        # institute_locations_list.append("Complete Challenges: Unused 31 Unlock")
        # institute_locations_list.append("Complete Challenges: Unused Jo Snow Unlock")
        # institute_locations_list.append("Complete Challenges: Unused 48 Unlock")
        # institute_locations_list.append("Complete Challenges: Unused 49 Unlock")
        # institute_locations_list.append("Complete Challenges: Unused 4B Unlock")
        # institute_locations_list.append("Complete Challenges: Jonathan Unlock")
        # institute_locations_list.append("Complete Challenges: Laser Unlock")


    if world.options.weapon_training:
        for weapon in FIRING_RANGE_WEAPONS:
            institute_locations_list.append(f"Firing Range: {weapon} - Bronze")
            institute_locations_list.append(f"Firing Range: {weapon} - Silver")
            institute_locations_list.append(f"Firing Range: {weapon} - Gold")


    if world.options.device_training:
        institute_locations_list.append("Device Training: Data Uplink")
        institute_locations_list.append("Device Training: ECM Mine")
        institute_locations_list.append("Device Training: CamSpy")
        institute_locations_list.append("Device Training: Night Vision")
        institute_locations_list.append("Device Training: Door Decoder")
        institute_locations_list.append("Device Training: R-Tracker")
        institute_locations_list.append("Device Training: IR Scanner")
        institute_locations_list.append("Device Training: X-Ray Scanner")
        institute_locations_list.append("Device Training: Disguise")
        institute_locations_list.append("Device Training: Cloaking Device")


    if world.options.holotraining:
        institute_locations_list.append("Holotraining 1: Looking Around")
        institute_locations_list.append("Holotraining 2: Movement 1")
        institute_locations_list.append("Holotraining 3: Movement 2")
        institute_locations_list.append("Holotraining 4: Unarmed Combat 1")
        institute_locations_list.append("Holotraining 5: Unarmed Combat 2")
        institute_locations_list.append("Holotraining 6: Live Combat 1")
        institute_locations_list.append("Holotraining 7: Live Combat 2")


    if world.options.completion_cheats \
            and ("Agent" in world.options.difficulties or "Special Agent" in world.options.difficulties or "Perfect Agent" in world.options.difficulties):
        defection_locations_list.append("Cheat Unlock: Complete dD Defection")

        investigation_locations_list.append("Cheat Unlock: Complete dD Investigation")

        extraction_locations_list.append("Cheat Unlock: Complete dD Extraction")

        villa_locations_list.append("Cheat Unlock: Complete Carrington Villa")

        chicago_locations_list.append("Cheat Unlock: Complete Chicago")

        g5_locations_list.append("Cheat Unlock: Complete G5 Building")

        infiltration_locations_list.append("Cheat Unlock: Complete A51 Infiltration")

        rescue_locations_list.append("Cheat Unlock: Complete A51 Rescue")

        escape_locations_list.append("Cheat Unlock: Complete A51 Escape")

        airbase_locations_list.append("Cheat Unlock: Complete Air Base")

        afo_locations_list.append("Cheat Unlock: Complete Air Force One")

        crashsite_locations_list.append("Cheat Unlock: Complete Crash Site")

        pelagic_locations_list.append("Cheat Unlock: Complete Pelagic II")

        deepsea_locations_list.append("Cheat Unlock: Complete Deep Sea")

        defense_locations_list.append("Cheat Unlock: Complete CI Defense")

        attackship_locations_list.append("Cheat Unlock: Complete Attack Ship")

        skedarruins_locations_list.append("Cheat Unlock: Complete Skedar Ruins")


    if world.options.timed_cheats:
        if "Agent" in world.options.difficulties:
            extraction_locations_list.append("Cheat Unlock: Complete dD Extraction (Agent) in under 2:03")

            g5_locations_list.append("Cheat Unlock: Complete G5 Building (Agent) in under 1:40")

            escape_locations_list.append("Cheat Unlock: Complete A51 Escape (Agent) in under 3:50")

            crashsite_locations_list.append("Cheat Unlock: Complete Crash Site (Agent) in under 2:50")

            defense_locations_list.append("Cheat Unlock: Complete CI Defense (Agent) in under 1:45")

        if "Special Agent" in world.options.difficulties:
            defection_locations_list.append("Cheat Unlock: Complete dD Defection (Special Agent) in under 1:30")

            villa_locations_list.append("Cheat Unlock: Complete Carrington Villa (Special Agent) in under 2:30")

            infiltration_locations_list.append("Cheat Unlock: Complete A51 Infiltration (Special Agent) in under 5:00")

            airbase_locations_list.append("Cheat Unlock: Complete Air Base (Special Agent) in under 3:11")

            pelagic_locations_list.append("Cheat Unlock: Complete Pelagic II (Special Agent) in under 7:07")

            attackship_locations_list.append("Cheat Unlock: Complete Attack Ship (Special Agent) in under 5:17")

        if "Perfect Agent" in world.options.difficulties:
            investigation_locations_list.append("Cheat Unlock: Complete dD Investigation (Perfect Agent) in under 6:30")

            chicago_locations_list.append("Cheat Unlock: Complete Chicago (Perfect Agent) in under 2:00")

            rescue_locations_list.append("Cheat Unlock: Complete A51 Rescue (Perfect Agent) in under 7:59")

            afo_locations_list.append("Cheat Unlock: Complete Air Force One (Perfect Agent) in under 3:55")

            deepsea_locations_list.append("Cheat Unlock: Complete Deep Sea (Perfect Agent) in under 7:27")

            skedarruins_locations_list.append("Cheat Unlock: Complete Skedar Ruins (Perfect Agent) in under 5:31")

    if world.options.weapon_cheats:
        institute_locations_list.append("Cheat Unlock: Get gold on Falcon 2, Falcon 2 (Silencer), and Falcon 2 (Scope)")
        institute_locations_list.append("Cheat Unlock: Get gold on MagSec 4, Mauler, Phoenix, DY357 Magnum, and DY357-LX")
        institute_locations_list.append("Cheat Unlock: Get gold on CMP150, Cyclone, Callisto NTG, and RC-P120")
        institute_locations_list.append("Cheat Unlock: Get gold on Laptop Gun, Dragon, K7 Avenger, AR34, and SuperDragon")
        institute_locations_list.append("Cheat Unlock: Get gold on Shotgun, Sniper Rifle, Rocket Launcher, and Slayer")
        institute_locations_list.append("Cheat Unlock: Get gold on Timed Mine, Proximity Mine, and Remote Mine")
        institute_locations_list.append("Cheat Unlock: Get gold on FarSight XR-20, Crossbow, Combat Knife, and Grenade")
        institute_locations_list.append("Cheat Unlock: Get gold on Tranquilizer, Reaper, and Devastator")


    if world.options.pickupsanity:
        defection_locations_list.append("dD Defection: 2F double Falcon 2 (silencer)")
        defection_locations_list.append("dD Defection: 3F tiny ammo box (on corner desk)")
        defection_locations_list.append("dD Defection: 3F tiny ammo box (on table near couch)")
        defection_locations_list.append("dD Defection: 2F tiny ammo box (on desk across the stairs)")
        defection_locations_list.append("dD Defection: 2F tiny ammo box (on desk across the elevator)")
        defection_locations_list.append("dD Defection: 2F Falcon 2 (silencer) (on desk)")
        defection_locations_list.append("dD Defection: 2F tiny ammo box (under stairs)")
        defection_locations_list.append("dD Defection: 1F CMP150 (on right of front desk)")
        defection_locations_list.append("dD Defection: 1F CMP150 (on left of front desk)")

        investigation_locations_list.append("dD Investigation: ammo box (front of room above the K7 Avenger)")
        investigation_locations_list.append("dD Investigation: ammo box (back of room above the K7 Avenger)")
        investigation_locations_list.append("dD Investigation: ammo box (front of Night Vision room)")
        investigation_locations_list.append("dD Investigation: ammo box (back of Night Vision room)")
        investigation_locations_list.append("dD Investigation: CMP150 (on front of table)")
        investigation_locations_list.append("dD Investigation: CMP150 (on back of table)")
        investigation_locations_list.append("dD Investigation: CMP150 (left of secret weapons compartment)")
        investigation_locations_list.append("dD Investigation: CMP150 (right of secret weapons compartment)")
        investigation_locations_list.append("dD Investigation: Proximity Mine (in radioactive room)")

        extraction_locations_list.append("dD Extraction: 1F DY357 Magnum (from fifth guard)")
        extraction_locations_list.append("dD Extraction: 4F Rocket Launcher")
        extraction_locations_list.append("dD Extraction: 4F Grenade (on Cassandra's desk)")
        extraction_locations_list.append("dD Extraction: 4F Dragon (in hidden room in Cassandra's office)")
        extraction_locations_list.append("dD Extraction: Rocket ammo box (on left)")
        extraction_locations_list.append("dD Extraction: Rocket ammo box (on right)")

        villa_locations_list.append("Carrington Villa: Devastator (in helipad crate)")
        villa_locations_list.append("Carrington Villa: 1st ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: 2nd ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: 3rd ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: 4th ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: 5th ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: 6th ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: 7th ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: 8th ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: 9th ammo box (in crate on observatory path)")
        villa_locations_list.append("Carrington Villa: double CMP150 (from sniper near the helipad)")

        chicago_locations_list.append("Chicago: BombSpy (in the dumpster)")
        chicago_locations_list.append("Chicago: double Falcon 2 (scope) (in the Pond Punk)")

        g5_locations_list.append("G5 Building: Crossbow (after knocking out the second guard)")

        infiltration_locations_list.append("A51 Infiltration: Rocket Launcher (in mine field)")

        rescue_locations_list.append("A51 Rescue: Phoenix (past locked hangar door)")

        rescue_locations_list.append("A51 Rescue: double Falcon 2 (silencer) (hidden in barrel)")

        escape_locations_list.append("A51 Escape: double Falcon 2 (scope) (behind you at the start)")
        escape_locations_list.append("A51 Escape: Remote Mine (in first room with guards)")

        airbase_locations_list.append("Air Base: double DY357 Magnum (after knocking out all NSA Lackeys)")
        airbase_locations_list.append("Air Base: Proximity Mine (past the cave)")

        afo_locations_list.append("Air Force One: Cyclone (in room right of stairs)")
        afo_locations_list.append("Air Force One: Cyclone (in room left of stairs)")

        crashsite_locations_list.append("Crash Site: DY357-LX (from disarming Trent)")
        crashsite_locations_list.append("Crash Site: Proximity Mine (from Elvis before doing any objective)")

        pelagic_locations_list.append("Pelagic II: double Falcon 2 (silencer) (without triggering the alarm)")

        deepsea_locations_list.append("Deep Sea: Proximity Mine (from guard in 2nd room with cloaked guards)")
        # deepsea_locations_list.append("Deep Sea: Shotgun (near Shield on the left path)")

        defense_locations_list.append("CI Defense: Devastator (dropped after saving most of the hostages)")

        attackship_locations_list.append("Attack Ship: double Mauler (dropped from Skedar in final room)")
        attackship_locations_list.append("Attack Ship: Slayer (in the room past green chambers)")

        skedarruins_locations_list.append("Skedar Ruins: double Phoenix (near the gap)")

        mbr_locations_list.append("Mr. Blonde's Revenge: 1F double CMP150 (from guard near bottom elevator)")
        mbr_locations_list.append("Mr. Blonde's Revenge: 3F tiny ammo box (on corner desk)")
        mbr_locations_list.append("Mr. Blonde's Revenge: 3F tiny ammo box (on table near couch)")
        mbr_locations_list.append("Mr. Blonde's Revenge: 2F tiny ammo box (on desk across the stairs)")
        mbr_locations_list.append("Mr. Blonde's Revenge: 2F tiny ammo box (on desk across the elevator)")
        mbr_locations_list.append("Mr. Blonde's Revenge: 2F Falcon 2 (on desk)")
        mbr_locations_list.append("Mr. Blonde's Revenge: 2F tiny ammo box (under stairs)")
        mbr_locations_list.append("Mr. Blonde's Revenge: 1F CMP150 (on right of front desk)")
        mbr_locations_list.append("Mr. Blonde's Revenge: 1F CMP150 (on left of front desk)")

        maiansos_locations_list.append("Maian SOS: double DY357-LX (from dual-wielding guard)")
        maiansos_locations_list.append("Maian SOS: Psychosis Gun (on desk near the start)")

        if "Agent" in world.options.difficulties:
            defection_locations_list.append("dD Defection (Agent): 1F Shield")

            investigation_locations_list.append("dD Investigation (Agent): Shield (on crate)")

            extraction_locations_list.append("dD Extraction (Agent): 2F Shield")

            villa_locations_list.append("Carrington Villa (Agent): Shield (on helipad crate)")
            villa_locations_list.append("Carrington Villa (Agent): Shield (in the bathroom)")

            chicago_locations_list.append("Chicago (Agent): Shield (near the taxi)")

            g5_locations_list.append("G5 Building (Agent): Shield (in room before the laser grids)")

            infiltration_locations_list.append("A51 Infiltration (Agent): Shield (near hoverbike)")

            rescue_locations_list.append("A51 Rescue (Agent): Shield (guard past first elevator)")

            escape_locations_list.append("A51 Escape (Agent): Shield (dropped by biotechnician)")

            airbase_locations_list.append("Air Base (Agent): Shield (dropped by NSA Lackey)")

            afo_locations_list.append("Air Force One (Agent): Shield (in small kitchen)")

            crashsite_locations_list.append("Crash Site (Agent): Shield (near the crashed UFO)")

            pelagic_locations_list.append("Pelagic II (Agent): Shield (on the helipad)")

            # deepsea_locations_list.append("Deep Sea (Agent): Pick up Shield dropped from Sniper guard")

            defense_locations_list.append("CI Defense (Agent): 2F Shield")

            skedarruins_locations_list.append("Skedar Ruins (Agent): Shield (behind the fallen pillar)")

            mbr_locations_list.append("Mr. Blonde's Revenge (Agent): 1F Shield")


        if "Agent" in world.options.difficulties or "Special Agent" in world.options.difficulties:
            defection_locations_list.append("dD Defection (Agent/Special): 3F Shield")

            investigation_locations_list.append("dD Investigation (Agent/Special): Shield (behind the glass)")

            chicago_locations_list.append("Chicago (Agent/Special): Shield (under stairs near Pond Punk)")

            g5_locations_list.append("G5 Building (Agent/Special): Shield (on stairs to the upper exit)")

            infiltration_locations_list.append("A51 Infiltration (Agent/Special): Shield (in the crawl space)")

            rescue_locations_list.append("A51 Rescue (Agent/Special): Shield (on desk near computer)")

            escape_locations_list.append("A51 Escape (Agent/Special): Shield (behind locked medical containment doors)")

            airbase_locations_list.append("Air Base (Agent/Special): Shield (in the safe)")

            afo_locations_list.append("Air Force One (Agent/Special): Shield (in piano room)")

            crashsite_locations_list.append("Crash Site (Agent/Special): Shield (behind President's clone)")

            pelagic_locations_list.append("Pelagic II (Agent/Special): Shield (on the sub hangar crate)")

            deepsea_locations_list.append("Deep Sea (Agent/Special): Shield (on the left path)")

            defense_locations_list.append("CI Defense (Agent/Special): Basement Shield")

            attackship_locations_list.append("Attack Ship (Agent/Special): Shield (on table)")

            skedarruins_locations_list.append("Skedar Ruins (Agent/Special): Shield (area past the gap to the right)")

            mbr_locations_list.append("Mr. Blonde's Revenge (Agent/Special): 3F Shield")


        if "Special Agent" in world.options.difficulties or "Perfect Agent" in world.options.difficulties:
            investigation_locations_list.append("dD Investigation: ammo box (front of room with one scientist)")
            investigation_locations_list.append("dD Investigation: ammo box (back of room with one scientist)")
            investigation_locations_list.append("dD Investigation: ammo box (front of room near two scientists)")
            investigation_locations_list.append("dD Investigation: ammo box (back of room near two scientists)")

            g5_locations_list.append("G5 Building: N-Bomb (near the upper exit)")

            infiltration_locations_list.append("A51 Infiltration: double MagSec 4 (after placing comms rider)")


        if "Perfect Agent" in world.options.difficulties:
            villa_locations_list.append("Carrington Villa (Perfect Agent): Sniper Rifle (in the bathroom)")

            attackship_locations_list.append("Attack Ship (Perfect Agent): De Vries' Necklace")

            mbr_locations_list.append("Mr. Blonde's Revenge (Perfect Agent): double Falcon 2 (from dataDyne Captain)")


        if world.options.mission_logic.value == MissionLogic.option_perfect:
            mbr_locations_list.append("Mr. Blonde's Revenge: 2F Laptop Gun")
            mbr_locations_list.append("Mr. Blonde's Revenge: 2F Falcon 2 (on right)")
            mbr_locations_list.append("Mr. Blonde's Revenge: 2F Falcon 2 (on left)")


        if "Perfect Agent" in world.options.difficulties \
                or world.options.mission_logic.value == MissionLogic.option_perfect:
            defection_locations_list.append("dD Defection: 2F Laptop Gun")
            defection_locations_list.append("dD Defection: 2F Falcon 2 (silencer) (on right)")
            defection_locations_list.append("dD Defection: 2F Falcon 2 (silencer) (on left)")

        if world.options.challenges:
            institute_locations_list.append("Challenge 1: Falcon 2")
            institute_locations_list.append("Challenge 1: CMP150")
            institute_locations_list.append("Challenge 1: Sniper Rifle")
            institute_locations_list.append("Challenge 1: DY357 Magnum")
            institute_locations_list.append("Challenge 1: Dragon")

            institute_locations_list.append("Challenge 2: Combat Knife")
            institute_locations_list.append("Challenge 2: Falcon 2")
            institute_locations_list.append("Challenge 2: Cyclone")
            institute_locations_list.append("Challenge 2: Dragon")
            institute_locations_list.append("Challenge 2: Rocket Launcher")

            institute_locations_list.append("Challenge 3: MagSec 4")
            institute_locations_list.append("Challenge 3: CMP150")
            institute_locations_list.append("Challenge 3: Timed Mine")
            institute_locations_list.append("Challenge 3: Dragon")
            institute_locations_list.append("Challenge 3: AR34")

            institute_locations_list.append("Challenge 4: MagSec 4")
            institute_locations_list.append("Challenge 4: CMP150")
            institute_locations_list.append("Challenge 4: Dragon")
            institute_locations_list.append("Challenge 4: K7 Avenger")
            institute_locations_list.append("Challenge 4: Shield")

            institute_locations_list.append("Challenge 5: Cyclone")
            institute_locations_list.append("Challenge 5: Grenade")
            institute_locations_list.append("Challenge 5: AR34")
            institute_locations_list.append("Challenge 5: FarSight XR-20")
            institute_locations_list.append("Challenge 5: Shield")

            institute_locations_list.append("Challenge 6: CMP150")
            institute_locations_list.append("Challenge 6: DY357 Magnum")
            institute_locations_list.append("Challenge 6: Shotgun")
            institute_locations_list.append("Challenge 6: K7 Avenger")
            institute_locations_list.append("Challenge 6: Shield")
            institute_locations_list.append("Challenge 6: Briefcase")

            institute_locations_list.append("Challenge 7: Falcon 2 (Silencer)")
            institute_locations_list.append("Challenge 7: MagSec 4")
            institute_locations_list.append("Challenge 7: Cyclone")
            institute_locations_list.append("Challenge 7: Grenade")
            institute_locations_list.append("Challenge 7: Shield")

            institute_locations_list.append("Challenge 8: MagSec 4")
            institute_locations_list.append("Challenge 8: K7 Avenger")
            institute_locations_list.append("Challenge 8: Shotgun")
            institute_locations_list.append("Challenge 8: SuperDragon")
            institute_locations_list.append("Challenge 8: Shield")
            institute_locations_list.append("Challenge 8: Briefcase")

            institute_locations_list.append("Challenge 9: Falcon 2")
            institute_locations_list.append("Challenge 9: DY357 Magnum")
            institute_locations_list.append("Challenge 9: Timed Mine")
            institute_locations_list.append("Challenge 9: Laptop Gun")
            institute_locations_list.append("Challenge 9: FarSight XR-20")

            institute_locations_list.append("Challenge 10: CMP150")
            institute_locations_list.append("Challenge 10: Cyclone")
            institute_locations_list.append("Challenge 10: Remote Mine")
            institute_locations_list.append("Challenge 10: AR34")
            institute_locations_list.append("Challenge 10: Shield")
            institute_locations_list.append("Challenge 10: Data Uplink")

            institute_locations_list.append("Challenge 11: MagSec 4")
            institute_locations_list.append("Challenge 11: Tranquilizer")
            institute_locations_list.append("Challenge 11: Shotgun")
            institute_locations_list.append("Challenge 11: K7 Avenger")
            institute_locations_list.append("Challenge 11: Shield")

            institute_locations_list.append("Challenge 12: Falcon 2 (Scope)")
            institute_locations_list.append("Challenge 12: Sniper Rifle")
            institute_locations_list.append("Challenge 12: Shotgun")
            institute_locations_list.append("Challenge 12: SuperDragon")
            institute_locations_list.append("Challenge 12: Shield")

            institute_locations_list.append("Challenge 13: Falcon 2 (Silencer)")
            institute_locations_list.append("Challenge 13: Tranquilizer")
            institute_locations_list.append("Challenge 13: Laptop Gun")
            institute_locations_list.append("Challenge 13: Grenade")
            institute_locations_list.append("Challenge 13: Reaper")

            institute_locations_list.append("Challenge 14: Cyclone")
            institute_locations_list.append("Challenge 14: SuperDragon")
            institute_locations_list.append("Challenge 14: K7 Avenger")
            institute_locations_list.append("Challenge 14: FarSight XR-20")
            institute_locations_list.append("Challenge 14: Cloaking Device")
            institute_locations_list.append("Challenge 14: Briefcase")

            institute_locations_list.append("Challenge 15: MagSec 4")
            institute_locations_list.append("Challenge 15: Dragon")
            institute_locations_list.append("Challenge 15: Shotgun")
            institute_locations_list.append("Challenge 15: Devastator")
            institute_locations_list.append("Challenge 15: Shield")
            institute_locations_list.append("Challenge 15: Briefcase")

            institute_locations_list.append("Challenge 16: Falcon 2")
            institute_locations_list.append("Challenge 16: K7 Avenger")
            institute_locations_list.append("Challenge 16: SuperDragon")
            institute_locations_list.append("Challenge 16: Proximity Mine")
            institute_locations_list.append("Challenge 16: Shield")

            institute_locations_list.append("Challenge 17: DY357 Magnum")
            institute_locations_list.append("Challenge 17: AR34")
            institute_locations_list.append("Challenge 17: Reaper")
            institute_locations_list.append("Challenge 17: Slayer")
            institute_locations_list.append("Challenge 17: Shield")

            institute_locations_list.append("Challenge 18: Falcon 2")
            institute_locations_list.append("Challenge 18: Phoenix")
            institute_locations_list.append("Challenge 18: Tranquilizer")
            institute_locations_list.append("Challenge 18: Laptop Gun")
            institute_locations_list.append("Challenge 18: Shield")
            institute_locations_list.append("Challenge 18: Cloaking Device")

            institute_locations_list.append("Challenge 19: CMP150")
            institute_locations_list.append("Challenge 19: Shotgun")
            institute_locations_list.append("Challenge 19: Rocket Launcher")
            institute_locations_list.append("Challenge 19: FarSight XR-20")
            institute_locations_list.append("Challenge 19: Shield")
            institute_locations_list.append("Challenge 19: Combat Boost")

            institute_locations_list.append("Challenge 20: Mauler")
            institute_locations_list.append("Challenge 20: Falcon 2")
            institute_locations_list.append("Challenge 20: MagSec 4")
            institute_locations_list.append("Challenge 20: DY357 Magnum")
            institute_locations_list.append("Challenge 20: Shield")

            institute_locations_list.append("Challenge 21: Mauler")
            institute_locations_list.append("Challenge 21: Reaper")
            institute_locations_list.append("Challenge 21: Shotgun")
            institute_locations_list.append("Challenge 21: Callisto NTG")
            institute_locations_list.append("Challenge 21: Cloaking Device")
            institute_locations_list.append("Challenge 21: Data Uplink")

            institute_locations_list.append("Challenge 22: Falcon 2")
            institute_locations_list.append("Challenge 22: Sniper Rifle")
            institute_locations_list.append("Challenge 22: Crossbow")
            institute_locations_list.append("Challenge 22: K7 Avenger")
            institute_locations_list.append("Challenge 22: Shield")
            institute_locations_list.append("Challenge 22: Briefcase")

            institute_locations_list.append("Challenge 23: MagSec 4")
            institute_locations_list.append("Challenge 23: Grenade")
            institute_locations_list.append("Challenge 23: Laptop Gun")
            institute_locations_list.append("Challenge 23: RC-P120")
            institute_locations_list.append("Challenge 23: Shield")
            institute_locations_list.append("Challenge 23: Combat Boost")

            institute_locations_list.append("Challenge 24: CMP150")
            institute_locations_list.append("Challenge 24: Tranquilizer")
            institute_locations_list.append("Challenge 24: Devastator")
            institute_locations_list.append("Challenge 24: SuperDragon")
            institute_locations_list.append("Challenge 24: DY357-LX")
            institute_locations_list.append("Challenge 24: Briefcase")

            institute_locations_list.append("Challenge 25: Mauler")
            institute_locations_list.append("Challenge 25: N-Bomb")
            institute_locations_list.append("Challenge 25: K7 Avenger")
            institute_locations_list.append("Challenge 25: FarSight XR-20")
            institute_locations_list.append("Challenge 25: Cloaking Device")

            institute_locations_list.append("Challenge 26: Falcon 2")
            institute_locations_list.append("Challenge 26: Mauler")
            institute_locations_list.append("Challenge 26: Cyclone")
            institute_locations_list.append("Challenge 26: Laptop Gun")
            institute_locations_list.append("Challenge 26: Reaper")

            institute_locations_list.append("Challenge 27: Falcon 2")
            institute_locations_list.append("Challenge 27: MagSec 4")
            institute_locations_list.append("Challenge 27: CMP150")
            institute_locations_list.append("Challenge 27: Rocket Launcher")
            institute_locations_list.append("Challenge 27: Shield")
            institute_locations_list.append("Challenge 27: Data Uplink")

            institute_locations_list.append("Challenge 28: Falcon 2")
            institute_locations_list.append("Challenge 28: Falcon 2 (Silencer)")
            institute_locations_list.append("Challenge 28: DY357 Magnum")
            institute_locations_list.append("Challenge 28: AR34")
            institute_locations_list.append("Challenge 28: Shotgun")
            institute_locations_list.append("Challenge 28: Briefcase")

            institute_locations_list.append("Challenge 29: Falcon 2")
            institute_locations_list.append("Challenge 29: Cyclone")
            institute_locations_list.append("Challenge 29: DY357 Magnum")
            institute_locations_list.append("Challenge 29: CMP150")
            institute_locations_list.append("Challenge 29: Dragon")

            institute_locations_list.append("Challenge 30: Falcon 2")
            institute_locations_list.append("Challenge 30: Falcon 2 (Scope)")
            institute_locations_list.append("Challenge 30: MagSec 4")
            institute_locations_list.append("Challenge 30: Mauler")
            institute_locations_list.append("Challenge 30: DY357 Magnum")

    if world.options.glassanity:
        dd_central_locations_list.append("dD Central: Top Glass Railing (stairs between roof and 4F)")
        dd_central_locations_list.append("dD Central: Bottom Glass Railing (stairs between roof and 4F)")
        dd_central_locations_list.append("dD Central: Top Window (stairs between roof and 4F)")
        dd_central_locations_list.append("dD Central: Middle Window (stairs between roof and 4F)")
        dd_central_locations_list.append("dD Central: Bottom Window (stairs between roof and 4F)")
        dd_central_locations_list.append("dD Central: 4F Window 1")
        dd_central_locations_list.append("dD Central: 4F Window 2")
        dd_central_locations_list.append("dD Central: 4F Window 3")
        dd_central_locations_list.append("dD Central: 4F Window 4")
        dd_central_locations_list.append("dD Central: 4F Window 5")
        dd_central_locations_list.append("dD Central: 4F Window 6")
        dd_central_locations_list.append("dD Central: 4F Window 7")
        dd_central_locations_list.append("dD Central: 4F Window 8")
        dd_central_locations_list.append("dD Central: 4F Window 9")
        dd_central_locations_list.append("dD Central: 4F Glass Railing 1")
        dd_central_locations_list.append("dD Central: 4F Glass Railing 2")
        dd_central_locations_list.append("dD Central: 4F Glass Railing 3")
        dd_central_locations_list.append("dD Central: 4F Glass Railing 4")
        dd_central_locations_list.append("dD Central: Cassandra's Office Window (left)")
        dd_central_locations_list.append("dD Central: Cassandra's Office Window (middle)")
        dd_central_locations_list.append("dD Central: Cassandra's Office Window (right)")
        dd_central_locations_list.append("dD Central: Cassandra's Office Window (top)")
        dd_central_locations_list.append("dD Central: Top Glass Railing (stairs between 4F and 2F)")
        dd_central_locations_list.append("dD Central: Bottom Glass Railing (stairs between 4F and 2F)")
        dd_central_locations_list.append("dD Central: Top Window (stairs between 4F and 2F)")
        dd_central_locations_list.append("dD Central: Middle Window (stairs between 4F and 2F)")
        dd_central_locations_list.append("dD Central: Bottom Window (stairs between 4F and 2F)")
        dd_central_locations_list.append("dD Central: 3F Glass 1 (near elevator)")
        dd_central_locations_list.append("dD Central: 3F Glass 2 (near elevator)")
        dd_central_locations_list.append("dD Central: 3F Glass 3 (near elevator)")
        dd_central_locations_list.append("dD Central: 3F Window 1")
        dd_central_locations_list.append("dD Central: 3F Window 2")
        dd_central_locations_list.append("dD Central: 3F Window 3")
        dd_central_locations_list.append("dD Central: 3F Window 4")
        dd_central_locations_list.append("dD Central: 3F Window 5")
        dd_central_locations_list.append("dD Central: 3F Window 6")
        dd_central_locations_list.append("dD Central: 3F Window 7")
        dd_central_locations_list.append("dD Central: 3F Window 8")
        dd_central_locations_list.append("dD Central: 3F Window 9")
        dd_central_locations_list.append("dD Central: 3F Window 10")
        dd_central_locations_list.append("dD Central: 3F Window 11")
        dd_central_locations_list.append("dD Central: 3F Window 12")
        dd_central_locations_list.append("dD Central: 3F Window 13")
        dd_central_locations_list.append("dD Central: 3F Window 14")
        dd_central_locations_list.append("dD Central: 3F Window 15")
        dd_central_locations_list.append("dD Central: 3F Window 16")
        dd_central_locations_list.append("dD Central: 3F Window 17")
        dd_central_locations_list.append("dD Central: 3F Window 18")
        dd_central_locations_list.append("dD Central: 2F Glass 1 (near elevator)")
        dd_central_locations_list.append("dD Central: 2F Glass 2 (near elevator)")
        dd_central_locations_list.append("dD Central: 2F Glass 3 (near elevator)")
        dd_central_locations_list.append("dD Central: 2F Window 1")
        dd_central_locations_list.append("dD Central: 2F Window 2")
        dd_central_locations_list.append("dD Central: 2F Window 3")
        dd_central_locations_list.append("dD Central: 2F Window 4")
        dd_central_locations_list.append("dD Central: 2F Window 5")
        dd_central_locations_list.append("dD Central: 2F Window 6")
        dd_central_locations_list.append("dD Central: 2F Window 7")
        dd_central_locations_list.append("dD Central: 2F Window 8")
        dd_central_locations_list.append("dD Central: 2F Window 9")
        dd_central_locations_list.append("dD Central: 2F Window 10")
        dd_central_locations_list.append("dD Central: 2F Window 11")
        dd_central_locations_list.append("dD Central: 2F Window 12")
        dd_central_locations_list.append("dD Central: 2F Window 13")
        dd_central_locations_list.append("dD Central: 2F Window 14")
        dd_central_locations_list.append("dD Central: 2F Window 15")
        dd_central_locations_list.append("dD Central: 2F Window 16")
        dd_central_locations_list.append("dD Central: 2F Window 17")
        dd_central_locations_list.append("dD Central: Left Elevator Glass 1")
        dd_central_locations_list.append("dD Central: Left Elevator Glass 2")
        dd_central_locations_list.append("dD Central: Right Elevator Glass 1")
        dd_central_locations_list.append("dD Central: Right Elevator Glass 2")
        dd_central_locations_list.append("dD Central: 1F Left Elevator Glass 1")
        dd_central_locations_list.append("dD Central: 1F Left Elevator Glass 2")
        dd_central_locations_list.append("dD Central: 1F Left Elevator Glass 3")
        dd_central_locations_list.append("dD Central: 1F Right Elevator Glass 1")
        dd_central_locations_list.append("dD Central: 1F Right Elevator Glass 2")
        dd_central_locations_list.append("dD Central: 1F Right Elevator Glass 3")
        dd_central_locations_list.append("dD Central: 1F Glass Railing 1")
        dd_central_locations_list.append("dD Central: 1F Glass Railing 2")
        dd_central_locations_list.append("dD Central: 1F Glass Railing 3")
        dd_central_locations_list.append("dD Central: 1F Glass Railing 4")
        dd_central_locations_list.append("dD Central: 1F Glass Railing 5")

        investigation_locations_list.append("dD Investigation: Glass Railing (near cleaning bot)")
        investigation_locations_list.append("dD Investigation: Glass on door (near cleaning bot)")
        investigation_locations_list.append("dD Investigation: Glass 1 (near computer)")
        investigation_locations_list.append("dD Investigation: Glass 2 (near computer)")
        investigation_locations_list.append("dD Investigation: Glass 1 (room with night vision)")
        investigation_locations_list.append("dD Investigation: Glass 2 (room with night vision)")
        investigation_locations_list.append("dD Investigation: Glass 3 (room with night vision)")
        investigation_locations_list.append("dD Investigation: Glass 4 (room with night vision)")
        investigation_locations_list.append("dD Investigation: Glass 5 (room with night vision)")
        investigation_locations_list.append("dD Investigation: Glass 6 (room with night vision)")
        investigation_locations_list.append("dD Investigation: Glass 7 (room with night vision)")
        investigation_locations_list.append("dD Investigation: Glass 8 (room with night vision)")
        investigation_locations_list.append("dD Investigation: Glass 1 (room with glass enclosure)")
        
        investigation_locations_list.append("dD Investigation: Glass on door 1 (sector 3 door)")
        investigation_locations_list.append("dD Investigation: Glass on door 2 (sector 3 door)")
        investigation_locations_list.append("dD Investigation: Glass 1 (big room near the end)")
        investigation_locations_list.append("dD Investigation: Glass 2 (big room near the end)")
        investigation_locations_list.append("dD Investigation: Glass 3 (big room near the end)")
        investigation_locations_list.append("dD Investigation: Glass 4 (big room near the end)")
        investigation_locations_list.append("dD Investigation: Glass 1 (right glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 2 (right glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 3 (right glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 4 (right glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 5 (right glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 6 (right glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 7 (right glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 8 (right glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 1 (front left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 2 (front left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 3 (front left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 4 (front left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 5 (front left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 6 (front left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 7 (front left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 8 (front left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 1 (back left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 2 (back left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 3 (back left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 4 (back left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 5 (back left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 6 (back left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 7 (back left glass pillar of big room)")
        investigation_locations_list.append("dD Investigation: Glass 8 (back left glass pillar of big room)")

        villa_locations_list.append("Carrington Villa: Glass Bottle 1")
        villa_locations_list.append("Carrington Villa: Glass Bottle 2")
        villa_locations_list.append("Carrington Villa: Glass Bottle 3")
        villa_locations_list.append("Carrington Villa: Glass Bottle 4")
        villa_locations_list.append("Carrington Villa: Glass Bottle 5")
        villa_locations_list.append("Carrington Villa: Glass Bottle 6")
        villa_locations_list.append("Carrington Villa: Glass Bottle 7")
        villa_locations_list.append("Carrington Villa: Glass Bottle 8")
        villa_locations_list.append("Carrington Villa: Glass Bottle 9")
        villa_locations_list.append("Carrington Villa: Glass Bottle 10")
        villa_locations_list.append("Carrington Villa: Glass Bottle 11")
        villa_locations_list.append("Carrington Villa: Glass Bottle 12")
        villa_locations_list.append("Carrington Villa: Glass Bottle 13")
        villa_locations_list.append("Carrington Villa: Glass Bottle 14")
        villa_locations_list.append("Carrington Villa: Glass Bottle 15")
        villa_locations_list.append("Carrington Villa: Glass Bottle 16")
        villa_locations_list.append("Carrington Villa: Glass Bottle 17")
        villa_locations_list.append("Carrington Villa: Glass Bottle 18")
        villa_locations_list.append("Carrington Villa: Glass Bottle 19")
        villa_locations_list.append("Carrington Villa: Glass Bottle 20")
        villa_locations_list.append("Carrington Villa: Glass Bottle 21")
        villa_locations_list.append("Carrington Villa: Glass Bottle 22")
        villa_locations_list.append("Carrington Villa: Glass Bottle 23")
        villa_locations_list.append("Carrington Villa: Glass Bottle 24")
        villa_locations_list.append("Carrington Villa: Glass Bottle 25")
        villa_locations_list.append("Carrington Villa: Glass Bottle 26")
        villa_locations_list.append("Carrington Villa: Glass Bottle 27")
        villa_locations_list.append("Carrington Villa: Glass Bottle 28")
        villa_locations_list.append("Carrington Villa: Glass Bottle 29")
        villa_locations_list.append("Carrington Villa: Glass Bottle 30")
        villa_locations_list.append("Carrington Villa: Glass Bottle 31")
        villa_locations_list.append("Carrington Villa: Glass Bottle 32")
        villa_locations_list.append("Carrington Villa: Glass Bottle 33")
        villa_locations_list.append("Carrington Villa: Glass Bottle 34")
        villa_locations_list.append("Carrington Villa: Glass Bottle 35")
        villa_locations_list.append("Carrington Villa: Glass Bottle 36")
        villa_locations_list.append("Carrington Villa: Glass Bottle 37")
        villa_locations_list.append("Carrington Villa: Glass Bottle 38")
        villa_locations_list.append("Carrington Villa: Glass Bottle 39")
        villa_locations_list.append("Carrington Villa: Glass Bottle 40")
        villa_locations_list.append("Carrington Villa: Glass Bottle 41")
        villa_locations_list.append("Carrington Villa: Glass Bottle 42")
        villa_locations_list.append("Carrington Villa: Glass Bottle 43")
        villa_locations_list.append("Carrington Villa: Glass Bottle 44")
        villa_locations_list.append("Carrington Villa: Glass Bottle 45")
        villa_locations_list.append("Carrington Villa: Glass Bottle 46")
        villa_locations_list.append("Carrington Villa: Glass Bottle 47")
        villa_locations_list.append("Carrington Villa: Glass Bottle 48")
        villa_locations_list.append("Carrington Villa: Glass Bottle 49")
        villa_locations_list.append("Carrington Villa: Glass Bottle 50")
        villa_locations_list.append("Carrington Villa: Glass Bottle 51")
        villa_locations_list.append("Carrington Villa: Glass Bottle 52")
        villa_locations_list.append("Carrington Villa: Glass Bottle 53")
        villa_locations_list.append("Carrington Villa: Glass Bottle 54")
        villa_locations_list.append("Carrington Villa: Glass Bottle 55")
        villa_locations_list.append("Carrington Villa: Glass Bottle 56")
        villa_locations_list.append("Carrington Villa: Glass Bottle 57")
        villa_locations_list.append("Carrington Villa: Glass Bottle 58")
        villa_locations_list.append("Carrington Villa: Glass Bottle 59")
        villa_locations_list.append("Carrington Villa: Glass Bottle 60")
        villa_locations_list.append("Carrington Villa: Glass Bottle 61")
        villa_locations_list.append("Carrington Villa: Glass Bottle 62")
        villa_locations_list.append("Carrington Villa: Glass Bottle 63")
        villa_locations_list.append("Carrington Villa: Glass Bottle 64")
        villa_locations_list.append("Carrington Villa: Glass Bottle 65")
        villa_locations_list.append("Carrington Villa: Glass Bottle 66")
        villa_locations_list.append("Carrington Villa: Glass Bottle 67")
        villa_locations_list.append("Carrington Villa: Glass Bottle 68")
        villa_locations_list.append("Carrington Villa: Glass Bottle 69")
        villa_locations_list.append("Carrington Villa: Glass Bottle 70")
        villa_locations_list.append("Carrington Villa: Glass Bottle 71")
        villa_locations_list.append("Carrington Villa: Glass Bottle 72")
        villa_locations_list.append("Carrington Villa: Glass Bottle 73")
        villa_locations_list.append("Carrington Villa: Glass Bottle 74")
        villa_locations_list.append("Carrington Villa: Glass Bottle 75")
        villa_locations_list.append("Carrington Villa: Glass Bottle 76")
        villa_locations_list.append("Carrington Villa: Glass Bottle 77")
        villa_locations_list.append("Carrington Villa: Glass Bottle 78")
        villa_locations_list.append("Carrington Villa: Glass Bottle 79")
        villa_locations_list.append("Carrington Villa: Glass Bottle 80")
        villa_locations_list.append("Carrington Villa: Glass Bottle 81")
        villa_locations_list.append("Carrington Villa: Glass Bottle 82")
        villa_locations_list.append("Carrington Villa: Glass Bottle 83")
        villa_locations_list.append("Carrington Villa: Glass Bottle 84")
        villa_locations_list.append("Carrington Villa: Glass Bottle 85")
        villa_locations_list.append("Carrington Villa: Glass Bottle 86")
        villa_locations_list.append("Carrington Villa: Glass Bottle 87")
        villa_locations_list.append("Carrington Villa: Glass Bottle 88")
        villa_locations_list.append("Carrington Villa: Glass Bottle 89")
        villa_locations_list.append("Carrington Villa: Glass Bottle 90")
        villa_locations_list.append("Carrington Villa: Glass Bottle 91")
        villa_locations_list.append("Carrington Villa: Glass Bottle 92")
        villa_locations_list.append("Carrington Villa: Glass Bottle 93")
        villa_locations_list.append("Carrington Villa: Glass Bottle 94")
        villa_locations_list.append("Carrington Villa: Glass Bottle 95")
        villa_locations_list.append("Carrington Villa: Glass Bottle 96")
        villa_locations_list.append("Carrington Villa: Glass Bottle 97")
        villa_locations_list.append("Carrington Villa: Glass Bottle 98")
        villa_locations_list.append("Carrington Villa: Glass Bottle 99")
        villa_locations_list.append("Carrington Villa: Glass Bottle 100")
        villa_locations_list.append("Carrington Villa: Glass Bottle 101")
        villa_locations_list.append("Carrington Villa: Glass Bottle 102")
        villa_locations_list.append("Carrington Villa: Glass Bottle 103")
        villa_locations_list.append("Carrington Villa: Glass Bottle 104")
        villa_locations_list.append("Carrington Villa: Glass Bottle 105")
        villa_locations_list.append("Carrington Villa: Glass Bottle 106")
        villa_locations_list.append("Carrington Villa: Glass Bottle 107")

        chicago_locations_list.append("Chicago: Glass 1 (above stacked barrels)")
        chicago_locations_list.append("Chicago: Glass 2 (above stacked barrels)")
        chicago_locations_list.append("Chicago: Glass 3 (above stacked barrels)")

        g5_locations_list.append("G5 Building: Glass 1 (2nd cloak guards room)")
        g5_locations_list.append("G5 Building: Glass 2 (2nd cloak guards room)")
        g5_locations_list.append("G5 Building: Door Glass 1 (1st door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 2 (1st door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 1 (2nd door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 2 (2nd door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 1 (3rd door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 2 (3rd door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 1 (4th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 2 (4th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 1 (5th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 2 (5th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 1 (6th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 2 (6th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 1 (7th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 2 (7th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 1 (8th door with glass)")
        g5_locations_list.append("G5 Building: Door Glass 2 (8th door with glass)")

        inner_a51_locations_list.append("Rescue/Escape/Maian SOS: Glass on door 1")
        inner_a51_locations_list.append("Rescue/Escape/Maian SOS: Glass on door 2")
        inner_a51_locations_list.append("Rescue/Escape/Maian SOS: Glass on medlab door")

        inner_a51_locations_list.append("Rescue/Maian SOS: Glass 1 (in medlab)")
        inner_a51_locations_list.append("Rescue/Maian SOS: Glass 2 (in medlab)")
        inner_a51_locations_list.append("Rescue/Maian SOS: Glass 3 (in medlab)")

        escape_locations_list.append("A51 Escape: Glass (near locked medical containment door)")
        escape_locations_list.append("A51 Escape: Glass on door (locked medical containment door)")

        maiansos_locations_list.append("Maian SOS: Glass 1 (first room)")
        maiansos_locations_list.append("Maian SOS: Glass 2 (first room)")
        maiansos_locations_list.append("Maian SOS: Glass 3 (first room)")

        airbase_locations_list.append("Air Base: Window (suitcase room)")
        airbase_locations_list.append("Air Base: Window (near security monitor)")
        airbase_locations_list.append("Air Base: Window 1 (next to flight plans room)")
        airbase_locations_list.append("Air Base: Window 2 (next to flight plans room)")
        airbase_locations_list.append("Air Base: Window 1 (near flight plans)")
        airbase_locations_list.append("Air Base: Window 2 (near flight plans)")

        pelagic_locations_list.append("Pelagic II: Glass on Door (1st door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (2nd door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (3rd door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (4th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (5th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (6th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (7th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (8th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (9th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (10th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (15th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (16th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (17th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (18th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (19th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (20th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (21th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (22nd door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (23rd door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (24th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (25th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (near the end)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (11th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (12th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (13th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door (14th door)")
        pelagic_locations_list.append("Pelagic II: Glass on Door 1 (lower floors)")
        pelagic_locations_list.append("Pelagic II: Glass on Door 2 (lower floors)")
        pelagic_locations_list.append("Pelagic II: Glass on Door 3 (lower floors)")

        defense_locations_list.append("CI Defense: 1F Glass Railing")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2")
        defense_locations_list.append("CI Defense: Basement Glass Railing 1")
        defense_locations_list.append("CI Defense: Basement Glass Railing 2")
        defense_locations_list.append("CI Defense: Basement Glass Railing 3")
        defense_locations_list.append("CI Defense: Basement Glass Railing 4")
        defense_locations_list.append("CI Defense: Basement Glass Railing 5")
        defense_locations_list.append("CI Defense: Basement Glass Railing 6")
        defense_locations_list.append("CI Defense: Basement Glass Railing 7")
        defense_locations_list.append("CI Defense: Basement Glass Railing 8")
        defense_locations_list.append("CI Defense: Basement Glass Railing 9")
        defense_locations_list.append("CI Defense: Basement Glass Railing 10")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (2nd door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (2nd door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (3rd door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (3rd door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (4th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (4th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (5th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (5th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (6th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (6th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (7th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (7th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (8th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (8th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (9th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (9th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (10th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (10th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (11th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (11th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (12th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (12th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 1 (13th door)")
        defense_locations_list.append("CI Defense: Basement Glass on Door 2 (13th door)")
        defense_locations_list.append("CI Defense: Firing Range Glass 1")
        defense_locations_list.append("CI Defense: Firing Range RC-P120 Glass")
        defense_locations_list.append("CI Defense: Firing Range Ceiling Glass 1")
        defense_locations_list.append("CI Defense: Firing Range Ceiling Glass 2")
        defense_locations_list.append("CI Defense: Firing Range Ceiling Glass 3")
        defense_locations_list.append("CI Defense: Firing Range Ceiling Glass 4")
        defense_locations_list.append("CI Defense: Device Lab Glass 1")
        defense_locations_list.append("CI Defense: Device Lab Glass 2")
        defense_locations_list.append("CI Defense: Info Room Glass 1")
        defense_locations_list.append("CI Defense: Info Room Glass 2")
        defense_locations_list.append("CI Defense: Joanna's Office Glass 1")
        defense_locations_list.append("CI Defense: Joanna's Office Glass 2")
        defense_locations_list.append("CI Defense: Carrington's Office Glass 1")
        defense_locations_list.append("CI Defense: Carrington's Office Glass 2")

        if "Special Agent" in world.options.difficulties or "Perfect Agent" in world.options.difficulties:
            investigation_locations_list.append("dD Investigation: Glass 1 (room with one scientist)")
            investigation_locations_list.append("dD Investigation: Glass 2 (room with one scientist)")
            investigation_locations_list.append("dD Investigation: Glass 3 (room with one scientist)")
            investigation_locations_list.append("dD Investigation: Glass 4 (room with one scientist)")
            investigation_locations_list.append("dD Investigation: Glass 5 (room with one scientist)")
            investigation_locations_list.append("dD Investigation: Glass 6 (room with one scientist)")
            investigation_locations_list.append("dD Investigation: Glass 7 (room with one scientist)")
            investigation_locations_list.append("dD Investigation: Glass 8 (room with one scientist)")
            investigation_locations_list.append("dD Investigation: Glass 1 (room near two scientists)")
            investigation_locations_list.append("dD Investigation: Glass 2 (room near two scientists)")
            investigation_locations_list.append("dD Investigation: Glass 3 (room near two scientists)")
            investigation_locations_list.append("dD Investigation: Glass 4 (room near two scientists)")

            pelagic_locations_list.append("Pelagic II: Glass on Door 4 (lower floors)")
            pelagic_locations_list.append("Pelagic II: Glass on Door 5 (lower floors)")
            pelagic_locations_list.append("Pelagic II: Glass on Door 6 (lower floors)")
            pelagic_locations_list.append("Pelagic II: Glass on Door 7 (lower floors)")

            attackship_locations_list.append("Attack Ship: Engine System Glass 1")
            attackship_locations_list.append("Attack Ship: Engine System Glass 2")
            attackship_locations_list.append("Attack Ship: Engine System Glass 3")
            attackship_locations_list.append("Attack Ship: Engine System Glass 4")
            attackship_locations_list.append("Attack Ship: Engine System Glass 5")
            attackship_locations_list.append("Attack Ship: Engine System Glass 6")

        if "Perfect Agent" in world.options.difficulties:
            pelagic_locations_list.append("Pelagic II: Glass on Door 1 (near research tapes)")
            pelagic_locations_list.append("Pelagic II: Glass on Door 2 (near research tapes)")

            deepsea_locations_list.append("Deep Sea: Glass 1 (1st power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (1st power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (1st power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (2nd power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (2nd power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (2nd power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (3rd power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (3rd power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (3rd power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (4th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (4th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (4th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (5th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (5th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (5th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 4 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 5 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 6 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 7 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 8 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 9 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 10 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 11 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 12 (6th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 4 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 5 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 6 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 7 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 8 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 9 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 10 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 11 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 12 (7th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 4 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 5 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 6 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 7 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 8 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 9 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 10 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 11 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 12 (8th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 4 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 5 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 6 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 7 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 8 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 9 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 10 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 11 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 12 (9th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 4 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 5 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 6 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 7 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 8 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 9 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 10 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 11 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 12 (10th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 4 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 5 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 6 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 7 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 8 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 9 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 10 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 11 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 12 (11th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 1 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 2 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 3 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 4 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 5 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 6 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 7 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 8 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 9 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 10 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 11 (12th power node)")
            deepsea_locations_list.append("Deep Sea: Glass 12 (12th power node)")

        if world.options.weapon_progression.value >= WeaponProgression.option_all_guns:
            investigation_locations_list.append("dD Investigation: Glass 2 (room with glass enclosure)")
            investigation_locations_list.append("dD Investigation: Glass 3 (room with glass enclosure)")

            g5_locations_list.append("G5 Building: Glass (first room)")

            airbase_locations_list.append("Air Base: Window (near escalator)")
            airbase_locations_list.append("Air Base: Window (in front of plane)")

            defense_locations_list.append("CI Defense: Firing Range Glass 2")
            defense_locations_list.append("CI Defense: Firing Range Glass 3")
            defense_locations_list.append("CI Defense: Firing Range Glass 4")
            defense_locations_list.append("CI Defense: Firing Range Glass 5")
            defense_locations_list.append("CI Defense: Firing Range Glass 6")
            defense_locations_list.append("CI Defense: Firing Range Glass 7")
            defense_locations_list.append("CI Defense: Firing Range Glass 8")

        if world.options.challenges:
            institute_locations_list.append("Grid: Floor Glass 1")
            institute_locations_list.append("Grid: Floor Glass 2")
            institute_locations_list.append("Grid: Floor Glass 3")
            institute_locations_list.append("Grid: Floor Glass 4")
            institute_locations_list.append("Grid: Floor Glass 5")
            institute_locations_list.append("Grid: Floor Glass 6")
            institute_locations_list.append("Grid: Floor Glass 7")
            institute_locations_list.append("Grid: Floor Glass 8")
            institute_locations_list.append("Grid: Floor Glass 9")
            institute_locations_list.append("Grid: Glass 1")
            institute_locations_list.append("Grid: Glass 2")
            institute_locations_list.append("Grid: Glass 3")
            institute_locations_list.append("Grid: Glass 4")
            institute_locations_list.append("Grid: Glass 5")
            institute_locations_list.append("Grid: Glass 6")
            institute_locations_list.append("Grid: Glass 7")
            institute_locations_list.append("Grid: Glass 8")
            institute_locations_list.append("Grid: Glass 9")
            institute_locations_list.append("Grid: Glass 10")
            institute_locations_list.append("Area 52: Glass 1")
            institute_locations_list.append("Area 52: Glass 2")
            institute_locations_list.append("Area 52: Glass 3")
            institute_locations_list.append("Area 52: Glass 4")
            institute_locations_list.append("Area 52: Glass 5")
            institute_locations_list.append("Area 52: Glass 6")
            institute_locations_list.append("Area 52: Glass 7")
            institute_locations_list.append("Area 52: Glass 8")


    institute_locations = get_location_names_with_ids(institute_locations_list)
    carrington_institute.add_locations(institute_locations, PerfectDarkLocation)

    defection_locations = get_location_names_with_ids(defection_locations_list)
    defection.add_locations(defection_locations, PerfectDarkLocation)

    investigation_locations = get_location_names_with_ids(investigation_locations_list)
    investigation.add_locations(investigation_locations, PerfectDarkLocation)

    extraction_locations = get_location_names_with_ids(extraction_locations_list)
    extraction.add_locations(extraction_locations, PerfectDarkLocation)

    villa_locations = get_location_names_with_ids(villa_locations_list)
    villa.add_locations(villa_locations, PerfectDarkLocation)

    chicago_locations = get_location_names_with_ids(chicago_locations_list)
    chicago.add_locations(chicago_locations, PerfectDarkLocation)

    g5_building_locations = get_location_names_with_ids(g5_locations_list)
    g5_building.add_locations(g5_building_locations, PerfectDarkLocation)

    infiltration_locations = get_location_names_with_ids(infiltration_locations_list)
    infiltration.add_locations(infiltration_locations, PerfectDarkLocation)

    rescue_locations = get_location_names_with_ids(rescue_locations_list)
    rescue.add_locations(rescue_locations, PerfectDarkLocation)

    escape_locations = get_location_names_with_ids(escape_locations_list)
    escape.add_locations(escape_locations, PerfectDarkLocation)

    air_base_locations = get_location_names_with_ids(airbase_locations_list)
    air_base.add_locations(air_base_locations, PerfectDarkLocation)

    air_force_one_locations = get_location_names_with_ids(afo_locations_list)
    air_force_one.add_locations(air_force_one_locations, PerfectDarkLocation)

    crash_site_locations = get_location_names_with_ids(crashsite_locations_list)
    crash_site.add_locations(crash_site_locations, PerfectDarkLocation)

    pelagic_locations = get_location_names_with_ids(pelagic_locations_list)
    pelagic.add_locations(pelagic_locations, PerfectDarkLocation)

    deep_sea_locations = get_location_names_with_ids(deepsea_locations_list)
    deep_sea.add_locations(deep_sea_locations, PerfectDarkLocation)

    institute_defense_locations = get_location_names_with_ids(defense_locations_list)
    institute_defense.add_locations(institute_defense_locations, PerfectDarkLocation)

    attack_ship_locations = get_location_names_with_ids(attackship_locations_list)
    attack_ship.add_locations(attack_ship_locations, PerfectDarkLocation)

    skedar_ruins_locations = get_location_names_with_ids(skedarruins_locations_list)
    skedar_ruins.add_locations(skedar_ruins_locations, PerfectDarkLocation)

    mbr_locations = get_location_names_with_ids(mbr_locations_list)
    mbr.add_locations(mbr_locations, PerfectDarkLocation)

    maian_sos_locations = get_location_names_with_ids(maiansos_locations_list)
    maian_sos.add_locations(maian_sos_locations, PerfectDarkLocation)

    war_locations = get_location_names_with_ids(war_locations_list)
    war.add_locations(war_locations, PerfectDarkLocation)

    duel_locations = get_location_names_with_ids(duel_locations_list)
    duel.add_locations(duel_locations, PerfectDarkLocation)

    dd_central_locations = get_location_names_with_ids(dd_central_locations_list)
    dd_central.add_locations(dd_central_locations, PerfectDarkLocation)

    inner_a51_locations = get_location_names_with_ids(inner_a51_locations_list)
    inner_a51.add_locations(inner_a51_locations, PerfectDarkLocation)

    # Make sure no progressive items are in Skedar Ruins
    if world.options.goal.value == Goal.option_complete_skedar_ruins:
        if "Agent" in world.options.difficulties:
            world.multiworld.get_location("Skedar Ruins (Agent): Identify temple targets", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Agent): Activate bridge", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Agent): Assassinate Skedar leader", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Complete: Skedar Ruins (Agent)", world.player).progress_type = LocationProgressType.EXCLUDED

        if "Special Agent" in world.options.difficulties:
            world.multiworld.get_location("Skedar Ruins (Special Agent): Identify temple targets", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Special Agent): Activate bridge", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Special Agent): Gain access to Inner Sanctum", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Special Agent): Assassinate Skedar leader", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Complete: Skedar Ruins (Special Agent)", world.player).progress_type = LocationProgressType.EXCLUDED

        if "Perfect Agent" in world.options.difficulties:
            world.multiworld.get_location("Skedar Ruins (Perfect Agent): Identify temple targets", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Perfect Agent): Activate bridge", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Perfect Agent): Gain access to Inner Sanctum", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Perfect Agent): Destroy secret Skedar army", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Skedar Ruins (Perfect Agent): Assassinate Skedar leader", world.player).progress_type = LocationProgressType.EXCLUDED
            world.multiworld.get_location("Complete: Skedar Ruins (Perfect Agent)", world.player).progress_type = LocationProgressType.EXCLUDED

        if world.options.completion_cheats:
            world.multiworld.get_location("Cheat Unlock: Complete Skedar Ruins", world.player).progress_type = LocationProgressType.EXCLUDED

        if world.options.timed_cheats and "Perfect Agent" in world.options.difficulties:
                world.multiworld.get_location("Cheat Unlock: Complete Skedar Ruins (Perfect Agent) in under 5:31", world.player).progress_type = LocationProgressType.EXCLUDED

        if world.options.pickupsanity:
            world.multiworld.get_location("Skedar Ruins: double Phoenix (near the gap)", world.player).progress_type = LocationProgressType.EXCLUDED

            if "Agent" in world.options.difficulties:
                world.multiworld.get_location("Skedar Ruins (Agent): Shield (behind the fallen pillar)", world.player).progress_type = LocationProgressType.EXCLUDED

            if "Agent" in world.options.difficulties or "Special Agent" in world.options.difficulties:
                world.multiworld.get_location("Skedar Ruins (Agent/Special): Shield (area past the gap to the right)", world.player).progress_type = LocationProgressType.EXCLUDED
