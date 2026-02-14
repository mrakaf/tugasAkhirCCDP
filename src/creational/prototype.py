"""
Prototype Pattern Implementation
================================
Creates new objects by cloning existing prototypes.

Pattern Components:
- Prototype: CharacterPrototype, PlotPrototype (abstract prototypes)
- ConcretePrototype: HeroArchetype, VillainArchetype, QuestPlot, etc.
"""

from abc import ABC, abstractmethod
from copy import deepcopy
from typing import Dict, List, Optional, Any
import random

from src.core.models import Character, CharacterRole, EmotionType


class Prototype(ABC):
    """
    Abstract Prototype interface.
    
    All prototypes must implement the clone method to create
    a copy of themselves.
    """
    
    @abstractmethod
    def clone(self) -> 'Prototype':
        """Create and return a copy of this prototype."""
        pass


class CharacterPrototype(Prototype):
    """
    Prototype for creating character archetypes.
    
    Allows cloning characters with modifications for variations
    (e.g., creating multiple similar minions from one template).
    """
    
    def __init__(
        self,
        name: str,
        role: CharacterRole,
        base_traits: List[str],
        base_abilities: List[str],
        backstory_template: str,
        motivation_template: str
    ):
        """
        Initialize a character prototype.
        
        Args:
            name: Default name (can be changed on clone)
            role: Character role
            base_traits: Core personality traits
            base_abilities: Core abilities
            backstory_template: Template for backstory generation
            motivation_template: Template for motivation
        """
        self.name = name
        self.role = role
        self.base_traits = base_traits
        self.base_abilities = base_abilities
        self.backstory_template = backstory_template
        self.motivation_template = motivation_template
    
    def clone(self) -> 'CharacterPrototype':
        """
        Create a deep copy of this prototype.
        
        Returns:
            A new CharacterPrototype with copied attributes
        """
        return deepcopy(self)
    
    def clone_with_variations(
        self,
        name: Optional[str] = None,
        additional_traits: Optional[List[str]] = None,
        additional_abilities: Optional[List[str]] = None,
        role_override: Optional[CharacterRole] = None
    ) -> Character:
        """
        Clone and create a Character with variations.
        
        Args:
            name: New name (or uses default if None)
            additional_traits: Extra traits to add
            additional_abilities: Extra abilities to add
            role_override: Override the role
            
        Returns:
            A new Character based on this prototype
        """
        # Start with base traits and abilities
        traits = self.base_traits.copy()
        abilities = self.base_abilities.copy()
        
        # Add variations
        if additional_traits:
            traits.extend(additional_traits)
        if additional_abilities:
            abilities.extend(additional_abilities)
        
        # Create the character
        return Character(
            name=name or self.name,
            role=role_override or self.role,
            traits=traits,
            abilities=abilities,
            backstory=self.backstory_template.format(name=name or self.name),
            motivation=self.motivation_template
        )
    
    def to_character(self) -> Character:
        """Convert prototype directly to Character."""
        return self.clone_with_variations()


class HeroArchetype(CharacterPrototype):
    """
    Concrete Prototype for hero characters.
    
    Represents the classic hero archetype with customizable attributes.
    """
    
    def __init__(self, hero_type: str = "classic"):
        """
        Initialize a hero archetype.
        
        Args:
            hero_type: Type of hero (classic, reluctant, anti)
        """
        self.hero_type = hero_type
        
        archetypes = {
            "classic": {
                "traits": ["brave", "honorable", "selfless"],
                "abilities": ["combat mastery", "inspiring presence", "quick thinking"],
                "backstory": "{name} was born to a humble family but always dreamed of greatness.",
                "motivation": "To protect the innocent and uphold justice."
            },
            "reluctant": {
                "traits": ["cautious", "resourceful", "secretly noble"],
                "abilities": ["survival instincts", "improvisation", "hidden strength"],
                "backstory": "{name} never wanted to be a hero, but destiny had other plans.",
                "motivation": "To protect loved ones and find peace."
            },
            "anti": {
                "traits": ["cynical", "pragmatic", "unexpectedly kind"],
                "abilities": ["street smart", "intimidation", "unconventional tactics"],
                "backstory": "{name} walked a dark path before finding redemption.",
                "motivation": "To atone for past mistakes through action."
            }
        }
        
        config = archetypes.get(hero_type, archetypes["classic"])
        
        super().__init__(
            name="The Hero",
            role=CharacterRole.PROTAGONIST,
            base_traits=config["traits"],
            base_abilities=config["abilities"],
            backstory_template=config["backstory"],
            motivation_template=config["motivation"]
        )


class VillainArchetype(CharacterPrototype):
    """
    Concrete Prototype for villain characters.
    
    Represents various villain archetypes.
    """
    
    def __init__(self, villain_type: str = "tyrant"):
        """
        Initialize a villain archetype.
        
        Args:
            villain_type: Type of villain (tyrant, mastermind, tragic)
        """
        self.villain_type = villain_type
        
        archetypes = {
            "tyrant": {
                "traits": ["domineering", "cruel", "ambitious"],
                "abilities": ["commanding presence", "military strategy", "intimidation"],
                "backstory": "{name} rose to power through force and fear.",
                "motivation": "To rule all and crush any opposition."
            },
            "mastermind": {
                "traits": ["calculating", "patient", "manipulative"],
                "abilities": ["genius intellect", "manipulation", "contingency planning"],
                "backstory": "{name} always saw the world as a chess game to be won.",
                "motivation": "To prove intellectual superiority over all."
            },
            "tragic": {
                "traits": ["wounded", "desperate", "once-noble"],
                "abilities": ["passion-fueled power", "determination", "nothing to lose"],
                "backstory": "{name} was twisted by tragedy into something dark.",
                "motivation": "To make the world pay for the pain suffered."
            }
        }
        
        config = archetypes.get(villain_type, archetypes["tyrant"])
        
        super().__init__(
            name="The Villain",
            role=CharacterRole.ANTAGONIST,
            base_traits=config["traits"],
            base_abilities=config["abilities"],
            backstory_template=config["backstory"],
            motivation_template=config["motivation"]
        )


class MentorArchetype(CharacterPrototype):
    """
    Concrete Prototype for mentor characters.
    """
    
    def __init__(self, mentor_type: str = "wise"):
        """
        Initialize a mentor archetype.
        
        Args:
            mentor_type: Type of mentor (wise, fallen, mysterious)
        """
        self.mentor_type = mentor_type
        
        archetypes = {
            "wise": {
                "traits": ["patient", "knowledgeable", "caring"],
                "abilities": ["ancient wisdom", "teaching", "foresight"],
                "backstory": "{name} has guided many heroes through the ages.",
                "motivation": "To pass on knowledge before time runs out."
            },
            "fallen": {
                "traits": ["regretful", "experienced", "protective"],
                "abilities": ["battle-hardened skills", "knowing the enemy", "sacrifice"],
                "backstory": "{name} was once a great hero who fell and seeks redemption.",
                "motivation": "To ensure the next generation succeeds where they failed."
            },
            "mysterious": {
                "traits": ["enigmatic", "powerful", "testing"],
                "abilities": ["hidden depths", "cryptic guidance", "appearing when needed"],
                "backstory": "{name}'s true nature and history remain unknown.",
                "motivation": "Only {name} truly knows their purpose."
            }
        }
        
        config = archetypes.get(mentor_type, archetypes["wise"])
        
        super().__init__(
            name="The Mentor",
            role=CharacterRole.MENTOR,
            base_traits=config["traits"],
            base_abilities=config["abilities"],
            backstory_template=config["backstory"],
            motivation_template=config["motivation"]
        )


class PlotPrototype(Prototype):
    """
    Prototype for plot templates.
    
    Allows cloning and customizing plot structures.
    """
    
    def __init__(
        self,
        plot_type: str,
        phases: List[str],
        key_events: List[str],
        themes: List[str]
    ):
        """
        Initialize a plot prototype.
        
        Args:
            plot_type: Type of plot structure
            phases: List of story phases
            key_events: Key events that should occur
            themes: Central themes
        """
        self.plot_type = plot_type
        self.phases = phases
        self.key_events = key_events
        self.themes = themes
    
    def clone(self) -> 'PlotPrototype':
        """Create a deep copy of this plot prototype."""
        return deepcopy(self)
    
    def clone_with_variations(
        self,
        additional_events: Optional[List[str]] = None,
        theme_override: Optional[List[str]] = None
    ) -> 'PlotPrototype':
        """
        Clone with modifications.
        
        Args:
            additional_events: Extra events to add
            theme_override: Replace themes
            
        Returns:
            New PlotPrototype with variations
        """
        cloned = self.clone()
        
        if additional_events:
            cloned.key_events.extend(additional_events)
        if theme_override:
            cloned.themes = theme_override
        
        return cloned


class QuestPlot(PlotPrototype):
    """Concrete Prototype for quest-type plots."""
    
    def __init__(self):
        super().__init__(
            plot_type="quest",
            phases=[
                "The Call to Adventure",
                "Gathering Allies",
                "The Road of Trials",
                "The Final Challenge",
                "Return with the Elixir"
            ],
            key_events=[
                "Hero receives the call",
                "Hero meets the mentor",
                "Hero gains companions",
                "Hero faces major setback",
                "Hero achieves transformation",
                "Hero confronts the antagonist",
                "Hero returns changed"
            ],
            themes=["growth", "courage", "friendship", "self-discovery"]
        )


class TragedyPlot(PlotPrototype):
    """Concrete Prototype for tragedy-type plots."""
    
    def __init__(self):
        super().__init__(
            plot_type="tragedy",
            phases=[
                "Height of Fortune",
                "The Fatal Flaw",
                "The Downfall Begins",
                "The Point of No Return",
                "The Catastrophe"
            ],
            key_events=[
                "Protagonist at peak",
                "Flaw is revealed",
                "First major mistake",
                "Consequences mount",
                "Allies fall away",
                "Final desperate act",
                "Tragic end"
            ],
            themes=["hubris", "fate", "consequence", "loss"]
        )


class RebirthPlot(PlotPrototype):
    """Concrete Prototype for rebirth-type plots."""
    
    def __init__(self):
        super().__init__(
            plot_type="rebirth",
            phases=[
                "Under the Shadow",
                "The Prison of Self",
                "Glimmers of Light",
                "Breaking Free",
                "Transformation Complete"
            ],
            key_events=[
                "Character trapped in darkness",
                "External force offers hope",
                "Character resists change",
                "Turning point moment",
                "Embrace of new self",
                "Old self symbolically dies",
                "Rebirth as better person"
            ],
            themes=["redemption", "transformation", "hope", "renewal"]
        )


class PrototypeRegistry:
    """
    Registry for managing and accessing prototypes.
    
    Provides a centralized way to store and retrieve prototypes.
    """
    
    def __init__(self):
        """Initialize with default prototypes."""
        self._prototypes: Dict[str, Prototype] = {}
        self._register_defaults()
    
    def _register_defaults(self) -> None:
        """Register default prototypes."""
        # Character prototypes
        self.register("hero_classic", HeroArchetype("classic"))
        self.register("hero_reluctant", HeroArchetype("reluctant"))
        self.register("hero_anti", HeroArchetype("anti"))
        
        self.register("villain_tyrant", VillainArchetype("tyrant"))
        self.register("villain_mastermind", VillainArchetype("mastermind"))
        self.register("villain_tragic", VillainArchetype("tragic"))
        
        self.register("mentor_wise", MentorArchetype("wise"))
        self.register("mentor_fallen", MentorArchetype("fallen"))
        self.register("mentor_mysterious", MentorArchetype("mysterious"))
        
        # Plot prototypes
        self.register("plot_quest", QuestPlot())
        self.register("plot_tragedy", TragedyPlot())
        self.register("plot_rebirth", RebirthPlot())
    
    def register(self, name: str, prototype: Prototype) -> None:
        """
        Register a prototype.
        
        Args:
            name: Name to register under
            prototype: The prototype instance
        """
        self._prototypes[name] = prototype
    
    def unregister(self, name: str) -> None:
        """
        Remove a prototype from the registry.
        
        Args:
            name: Name of prototype to remove
        """
        if name in self._prototypes:
            del self._prototypes[name]
    
    def get(self, name: str) -> Optional[Prototype]:
        """
        Get a clone of a registered prototype.
        
        Args:
            name: Name of the prototype
            
        Returns:
            A cloned prototype or None if not found
        """
        prototype = self._prototypes.get(name)
        if prototype:
            return prototype.clone()
        return None
    
    def list_prototypes(self) -> List[str]:
        """List all registered prototype names."""
        return list(self._prototypes.keys())
    
    def get_character_prototype(self, name: str) -> Optional[CharacterPrototype]:
        """Get a character prototype by name."""
        proto = self.get(name)
        if isinstance(proto, CharacterPrototype):
            return proto
        return None
    
    def get_plot_prototype(self, name: str) -> Optional[PlotPrototype]:
        """Get a plot prototype by name."""
        proto = self.get(name)
        if isinstance(proto, PlotPrototype):
            return proto
        return None


# Global registry instance
prototype_registry = PrototypeRegistry()


# Convenience exports
__all__ = [
    'Prototype',
    'CharacterPrototype',
    'HeroArchetype',
    'VillainArchetype',
    'MentorArchetype',
    'PlotPrototype',
    'QuestPlot',
    'TragedyPlot',
    'RebirthPlot',
    'PrototypeRegistry',
    'prototype_registry'
]
