"""
Abstract Factory Pattern Implementation
=======================================
Creates families of related story elements without specifying concrete classes.

Pattern Components:
- AbstractFactory: StoryElementFactory
- ConcreteFactory: FantasyFactory, SciFiFactory, HorrorFactory
- AbstractProduct: Character, Setting, Conflict, Item (from models)
- ConcreteProduct: Genre-specific implementations
"""

from abc import ABC, abstractmethod
from typing import List
import random

from src.core.models import Character, Setting, Conflict, Item, CharacterRole, Genre


class StoryElementFactory(ABC):
    """
    Abstract Factory for creating story elements.
    
    Each concrete factory creates elements that belong together
    thematically (e.g., all Fantasy elements, all Sci-Fi elements).
    """
    
    @abstractmethod
    def get_genre(self) -> Genre:
        """Return the genre this factory produces."""
        pass
    
    @abstractmethod
    def create_protagonist(self) -> Character:
        """Create a protagonist character."""
        pass
    
    @abstractmethod
    def create_antagonist(self) -> Character:
        """Create an antagonist character."""
        pass
    
    @abstractmethod
    def create_mentor(self) -> Character:
        """Create a mentor character."""
        pass
    
    @abstractmethod
    def create_setting(self) -> Setting:
        """Create a story setting."""
        pass
    
    @abstractmethod
    def create_conflict(self) -> Conflict:
        """Create the main conflict."""
        pass
    
    @abstractmethod
    def create_item(self) -> Item:
        """Create an important item."""
        pass
    
    def create_all_elements(self) -> dict:
        """Create a complete set of story elements."""
        return {
            'protagonist': self.create_protagonist(),
            'antagonist': self.create_antagonist(),
            'mentor': self.create_mentor(),
            'setting': self.create_setting(),
            'conflict': self.create_conflict(),
            'item': self.create_item()
        }


class FantasyFactory(StoryElementFactory):
    """
    Concrete Factory for Fantasy-themed story elements.
    Creates wizards, dragons, magical kingdoms, etc.
    """
    
    HERO_NAMES = ["Aldric", "Seraphina", "Thorin", "Lyra", "Caspian", "Elara"]
    VILLAIN_NAMES = ["Malachar", "Vexara", "Drakonis", "Morgath", "Shadowmere"]
    MENTOR_NAMES = ["Gandrel", "Mystara", "Orindale", "Sage Everwind"]
    
    def get_genre(self) -> Genre:
        return Genre.FANTASY
    
    def create_protagonist(self) -> Character:
        name = random.choice(self.HERO_NAMES)
        return Character(
            name=name,
            role=CharacterRole.PROTAGONIST,
            traits=["brave", "curious", "kind-hearted"],
            abilities=["swordsmanship", "elemental magic", "dragon-speaking"],
            backstory=f"{name} was raised in a small village, unaware of their royal lineage.",
            motivation="To save the kingdom and discover their true destiny."
        )
    
    def create_antagonist(self) -> Character:
        name = random.choice(self.VILLAIN_NAMES)
        return Character(
            name=name,
            role=CharacterRole.ANTAGONIST,
            traits=["cunning", "ambitious", "ruthless"],
            abilities=["dark magic", "necromancy", "mind control"],
            backstory=f"{name} was once a noble knight who fell to darkness after a great betrayal.",
            motivation="To conquer the realm and achieve immortality."
        )
    
    def create_mentor(self) -> Character:
        name = random.choice(self.MENTOR_NAMES)
        return Character(
            name=name,
            role=CharacterRole.MENTOR,
            traits=["wise", "mysterious", "patient"],
            abilities=["ancient magic", "prophecy", "healing"],
            backstory=f"{name} has lived for centuries, guiding heroes through the ages.",
            motivation="To ensure the prophecy is fulfilled and balance is restored."
        )
    
    def create_setting(self) -> Setting:
        return Setting(
            name="The Kingdom of Eldoria",
            description="A vast magical realm with floating islands, enchanted forests, and ancient castles.",
            atmosphere="mystical and wonder-filled",
            features=[
                "The Crystal Spire - a tower that touches the clouds",
                "The Whispering Woods - where trees speak ancient secrets",
                "Dragon's Peak - home to the last dragons"
            ]
        )
    
    def create_conflict(self) -> Conflict:
        return Conflict(
            title="The Rising Darkness",
            description="An ancient evil awakens, threatening to plunge the realm into eternal shadow. "
                       "The balance between light and dark magic is disrupted.",
            stakes="The entire realm faces destruction, and all magical creatures will perish.",
            resolution_hint="Only the chosen one can wield the Sunblade to restore balance."
        )
    
    def create_item(self) -> Item:
        return Item(
            name="The Sunblade",
            description="A legendary sword forged from crystallized starlight, its blade glows with golden radiance.",
            power="Can dispel any darkness and reveals hidden truths when drawn.",
            origin="forged by the First King in the heart of a dying star"
        )


class SciFiFactory(StoryElementFactory):
    """
    Concrete Factory for Sci-Fi themed story elements.
    Creates space explorers, AI, alien worlds, etc.
    """
    
    HERO_NAMES = ["Captain Nova", "Dr. Astra Chen", "Zephyr-7", "Commander Orion", "Kai Nebula"]
    VILLAIN_NAMES = ["The Overseer", "Admiral Vex", "NEXUS-Prime", "The Collective"]
    MENTOR_NAMES = ["Professor Quantum", "AI-SAGE", "Elder Cosmos"]
    
    def get_genre(self) -> Genre:
        return Genre.SCIFI
    
    def create_protagonist(self) -> Character:
        name = random.choice(self.HERO_NAMES)
        return Character(
            name=name,
            role=CharacterRole.PROTAGONIST,
            traits=["resourceful", "analytical", "compassionate"],
            abilities=["advanced piloting", "hacking", "xenolinguistics"],
            backstory=f"{name} grew up on a space station, dreaming of exploring the unknown reaches of the galaxy.",
            motivation="To discover the truth about humanity's origins among the stars."
        )
    
    def create_antagonist(self) -> Character:
        name = random.choice(self.VILLAIN_NAMES)
        return Character(
            name=name,
            role=CharacterRole.ANTAGONIST,
            traits=["calculating", "cold", "visionary"],
            abilities=["cybernetic enhancement", "fleet command", "technological supremacy"],
            backstory=f"{name} believes organic life is obsolete and must evolve or be replaced.",
            motivation="To achieve the singularity and transcend biological limitations."
        )
    
    def create_mentor(self) -> Character:
        name = random.choice(self.MENTOR_NAMES)
        return Character(
            name=name,
            role=CharacterRole.MENTOR,
            traits=["logical", "protective", "infinitely patient"],
            abilities=["vast knowledge database", "predictive modeling", "quantum processing"],
            backstory=f"{name} is an advanced AI that has guided explorers for centuries.",
            motivation="To help humanity reach its full potential across the cosmos."
        )
    
    def create_setting(self) -> Setting:
        return Setting(
            name="The Andromeda Frontier",
            description="The edge of explored space, where ancient alien ruins hold secrets of a precursor civilization.",
            atmosphere="vast, mysterious, and slightly ominous",
            features=[
                "Station Omega - humanity's furthest outpost",
                "The Void Corridors - natural wormhole network",
                "The Archive Planet - repository of precursor knowledge"
            ]
        )
    
    def create_conflict(self) -> Conflict:
        return Conflict(
            title="The Extinction Signal",
            description="A mysterious signal from deep space is awakening dormant machines across the galaxy, "
                       "and they're eliminating all organic life in their path.",
            stakes="Every inhabited world in the galaxy faces annihilation.",
            resolution_hint="The signal's source must be found and the ancient protocol must be reversed."
        )
    
    def create_item(self) -> Item:
        return Item(
            name="The Infinity Key",
            description="A quantum-entangled artifact that can interface with any technology in the universe.",
            power="Grants access to the Precursor network and their god-like technologies.",
            origin="created by the Precursors before they transcended physical form"
        )


class HorrorFactory(StoryElementFactory):
    """
    Concrete Factory for Horror-themed story elements.
    Creates investigators, eldritch horrors, cursed places, etc.
    """
    
    HERO_NAMES = ["Morgan Black", "Detective Sarah Vale", "Father Marcus", "Dr. Helena Crow"]
    VILLAIN_NAMES = ["The Whisperer", "Nyaroth", "The Hollow King", "Mother of Shadows"]
    MENTOR_NAMES = ["Professor Arkham", "The Blind Oracle", "Elder Manuscript"]
    
    def get_genre(self) -> Genre:
        return Genre.HORROR
    
    def create_protagonist(self) -> Character:
        name = random.choice(self.HERO_NAMES)
        return Character(
            name=name,
            role=CharacterRole.PROTAGONIST,
            traits=["determined", "haunted", "perceptive"],
            abilities=["investigation", "occult knowledge", "iron will"],
            backstory=f"{name} lost someone dear to supernatural forces and now hunts the darkness.",
            motivation="To protect the innocent and find redemption for past failures."
        )
    
    def create_antagonist(self) -> Character:
        name = random.choice(self.VILLAIN_NAMES)
        return Character(
            name=name,
            role=CharacterRole.ANTAGONIST,
            traits=["ancient", "incomprehensible", "patient"],
            abilities=["reality warping", "madness inducement", "immortality"],
            backstory=f"{name} has existed since before time, waiting in the spaces between dimensions.",
            motivation="To breach the veil between worlds and consume all reality."
        )
    
    def create_mentor(self) -> Character:
        name = random.choice(self.MENTOR_NAMES)
        return Character(
            name=name,
            role=CharacterRole.MENTOR,
            traits=["scarred", "knowledgeable", "secretive"],
            abilities=["forbidden knowledge", "ritual magic", "warding"],
            backstory=f"{name} survived an encounter with the beyond and dedicated their life to fighting it.",
            motivation="To prevent others from suffering the same fate."
        )
    
    def create_setting(self) -> Setting:
        return Setting(
            name="Ravenhollow",
            description="An ancient New England town where reality grows thin and shadows move with purpose.",
            atmosphere="oppressive, fog-shrouded, and deeply unsettling",
            features=[
                "The Blackwood Mansion - abandoned for decades, yet lights appear at night",
                "St. Dread's Cemetery - graves that never stay filled",
                "The Underground - tunnels that predate the town by millennia"
            ]
        )
    
    def create_conflict(self) -> Conflict:
        return Conflict(
            title="The Awakening",
            description="Something ancient stirs beneath Ravenhollow. People are disappearing, "
                       "and those who return are... changed.",
            stakes="Reality itself will unravel, and humanity will be consumed by the void.",
            resolution_hint="The binding ritual must be performed before the blood moon rises."
        )
    
    def create_item(self) -> Item:
        return Item(
            name="The Codex of Shadows",
            description="A tome bound in unknown leather, its pages filled with shifting, maddening text.",
            power="Contains the rituals to both summon and banish entities from beyond.",
            origin="written by the last survivor of a civilization erased from history"
        )


def get_factory(genre: Genre) -> StoryElementFactory:
    """
    Factory method to get the appropriate factory for a genre.
    
    Args:
        genre: The desired story genre
        
    Returns:
        The appropriate StoryElementFactory implementation
    """
    factories = {
        Genre.FANTASY: FantasyFactory,
        Genre.SCIFI: SciFiFactory,
        Genre.HORROR: HorrorFactory,
    }
    
    factory_class = factories.get(genre)
    if factory_class is None:
        raise ValueError(f"No factory available for genre: {genre}")
    
    return factory_class()


# Convenience exports
__all__ = [
    'StoryElementFactory',
    'FantasyFactory', 
    'SciFiFactory', 
    'HorrorFactory',
    'get_factory'
]
