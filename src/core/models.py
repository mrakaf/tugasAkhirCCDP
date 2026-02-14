"""
Core Models for Procedural Story Generator
==========================================
Base classes and data structures used throughout the engine.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from enum import Enum
import uuid


class Genre(Enum):
    """Available story genres/themes."""
    FANTASY = "fantasy"
    SCIFI = "sci-fi"
    HORROR = "horror"
    ROMANCE = "romance"


class CharacterRole(Enum):
    """Character roles in the story."""
    PROTAGONIST = "protagonist"
    ANTAGONIST = "antagonist"
    MENTOR = "mentor"
    SIDEKICK = "sidekick"
    LOVE_INTEREST = "love_interest"
    NEUTRAL = "neutral"


class EmotionType(Enum):
    """Types of character emotions."""
    HAPPY = "happy"
    SAD = "sad"
    ANGRY = "angry"
    FEARFUL = "fearful"
    DETERMINED = "determined"
    HOPEFUL = "hopeful"
    DESPERATE = "desperate"


@dataclass
class Character:
    """
    Represents a character in the story.
    
    Attributes:
        id: Unique identifier
        name: Character's name
        role: Role in the story (protagonist, antagonist, etc.)
        traits: List of personality traits
        abilities: List of special abilities
        backstory: Character's background story
        motivation: What drives the character
        current_emotion: Current emotional state
    """
    name: str
    role: CharacterRole
    traits: List[str] = field(default_factory=list)
    abilities: List[str] = field(default_factory=list)
    backstory: str = ""
    motivation: str = ""
    current_emotion: EmotionType = EmotionType.DETERMINED
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    
    def describe(self) -> str:
        """Generate a description of the character."""
        traits_str = ", ".join(self.traits) if self.traits else "mysterious"
        abilities_str = ", ".join(self.abilities) if self.abilities else "unknown powers"
        return (
            f"{self.name} is a {traits_str} {self.role.value}. "
            f"They possess {abilities_str}. {self.backstory}"
        )


@dataclass  
class Setting:
    """
    Represents a story setting/location.
    
    Attributes:
        name: Name of the location
        description: Detailed description
        atmosphere: The mood/atmosphere
        features: Notable features of the location
    """
    name: str
    description: str
    atmosphere: str = "mysterious"
    features: List[str] = field(default_factory=list)
    
    def describe(self) -> str:
        """Generate a description of the setting."""
        features_str = ", ".join(self.features) if self.features else ""
        return f"{self.name}: {self.description} The atmosphere is {self.atmosphere}. {features_str}"


@dataclass
class Conflict:
    """
    Represents the central conflict of the story.
    
    Attributes:
        title: Brief title of the conflict
        description: Detailed description
        stakes: What's at risk
        resolution_hint: Possible way to resolve
    """
    title: str
    description: str
    stakes: str = "Everything hangs in the balance"
    resolution_hint: str = ""
    
    def describe(self) -> str:
        """Generate a description of the conflict."""
        return f"CONFLICT: {self.title}\n{self.description}\nStakes: {self.stakes}"


@dataclass
class Item:
    """
    Represents an important item in the story.
    
    Attributes:
        name: Name of the item
        description: What the item looks like
        power: Special power or significance
        origin: Where the item came from
    """
    name: str
    description: str
    power: str = ""
    origin: str = "unknown origin"
    
    def describe(self) -> str:
        """Generate a description of the item."""
        return f"{self.name}: {self.description} {self.power} It has {self.origin}."


@dataclass
class StoryMetadata:
    """
    Metadata about the generated story.
    
    Attributes:
        title: Story title
        genre: Story genre
        author: Generator info
        word_count: Approximate word count
        patterns_used: List of design patterns used
    """
    title: str = "Untitled Story"
    genre: Genre = Genre.FANTASY
    author: str = "Procedural Story Generator"
    word_count: int = 0
    patterns_used: List[str] = field(default_factory=list)


@dataclass
class Story:
    """
    The complete story container.
    
    Attributes:
        metadata: Story metadata
        characters: List of characters
        settings: List of settings
        conflict: Main conflict
        items: Important items
        content: The actual story content (list of narrative elements)
    """
    metadata: StoryMetadata = field(default_factory=StoryMetadata)
    characters: List[Character] = field(default_factory=list)
    settings: List[Setting] = field(default_factory=list)
    conflict: Optional[Conflict] = None
    items: List[Item] = field(default_factory=list)
    content: List[Any] = field(default_factory=list)
    
    def get_protagonist(self) -> Optional[Character]:
        """Get the main protagonist."""
        for char in self.characters:
            if char.role == CharacterRole.PROTAGONIST:
                return char
        return self.characters[0] if self.characters else None
    
    def get_antagonist(self) -> Optional[Character]:
        """Get the main antagonist."""
        for char in self.characters:
            if char.role == CharacterRole.ANTAGONIST:
                return char
        return None
    
    def add_character(self, character: Character) -> None:
        """Add a character to the story."""
        self.characters.append(character)
    
    def add_setting(self, setting: Setting) -> None:
        """Add a setting to the story."""
        self.settings.append(setting)
    
    def add_item(self, item: Item) -> None:
        """Add an item to the story."""
        self.items.append(item)
