"""
Decorator Pattern Implementation
================================
Dynamically adds responsibilities to character objects.

Pattern Components:
- Component: BaseCharacter (interface/abstract)
- ConcreteComponent: SimpleCharacter
- Decorator: CharacterDecorator (abstract decorator)
- ConcreteDecorator: PowerDecorator, CurseDecorator, TitleDecorator, etc.
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from dataclasses import dataclass, field




class CharacterComponent(ABC):
    """
    Component interface for the Decorator pattern.
    
    Defines the interface that both concrete characters
    and decorators must implement.
    """
    
    @abstractmethod
    def get_name(self) -> str:
        """Get character name."""
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        """Get character description."""
        pass
    
    @abstractmethod
    def get_power_level(self) -> int:
        """Get character power level (0-100)."""
        pass
    
    @abstractmethod
    def get_abilities(self) -> List[str]:
        """Get list of abilities."""
        pass
    
    @abstractmethod
    def get_modifiers(self) -> List[str]:
        """Get list of active modifiers (decorations)."""
        pass
    
    @abstractmethod
    def perform_action(self) -> str:
        """Perform character's action in combat/story."""
        pass


class SimpleCharacter(CharacterComponent):
    """
    ConcreteComponent - A basic character without decorations.
    
    This is the base character that can be enhanced with decorators.
    """
    
    def __init__(
        self,
        name: str,
        base_description: str = "",
        base_power: int = 50,
        base_abilities: Optional[List[str]] = None
    ):
        """
        Initialize a simple character.
        
        Args:
            name: Character name
            base_description: Basic description
            base_power: Base power level (0-100)
            base_abilities: List of base abilities
        """
        self._name = name
        self._description = base_description or f"{name} is a character of unknown origin."
        self._power = max(0, min(100, base_power))  # Clamp 0-100
        self._abilities = base_abilities or ["basic combat"]
    
    def get_name(self) -> str:
        """Get the character's name."""
        return self._name
    
    def get_description(self) -> str:
        """Get the character's description."""
        return self._description
    
    def get_power_level(self) -> int:
        """Get the base power level."""
        return self._power
    
    def get_abilities(self) -> List[str]:
        """Get the base abilities."""
        return self._abilities.copy()
    
    def get_modifiers(self) -> List[str]:
        """Base character has no modifiers."""
        return []
    
    def perform_action(self) -> str:
        """Perform a basic action."""
        return f"{self._name} attacks with basic combat skills!"


class CharacterDecorator(CharacterComponent):
    """
    Abstract Decorator - Wraps a CharacterComponent.
    
    Maintains a reference to a component and delegates
    all operations to it, allowing subclasses to add behavior.
    """
    
    def __init__(self, character: CharacterComponent):
        """
        Initialize the decorator.
        
        Args:
            character: The character component to wrap
        """
        self._wrapped = character
    
    @property
    def wrapped(self) -> CharacterComponent:
        """Get the wrapped component."""
        return self._wrapped
    
    def get_name(self) -> str:
        """Delegate to wrapped component."""
        return self._wrapped.get_name()
    
    def get_description(self) -> str:
        """Delegate to wrapped component."""
        return self._wrapped.get_description()
    
    def get_power_level(self) -> int:
        """Delegate to wrapped component."""
        return self._wrapped.get_power_level()
    
    def get_abilities(self) -> List[str]:
        """Delegate to wrapped component."""
        return self._wrapped.get_abilities()
    
    def get_modifiers(self) -> List[str]:
        """Delegate to wrapped component."""
        return self._wrapped.get_modifiers()
    
    def perform_action(self) -> str:
        """Delegate to wrapped component."""
        return self._wrapped.perform_action()


class MagicPowerDecorator(CharacterDecorator):
    """
    ConcreteDecorator - Adds magical powers to a character.
    """
    
    def __init__(
        self,
        character: CharacterComponent,
        magic_type: str = "arcane",
        power_boost: int = 15
    ):
        """
        Initialize the magic power decorator.
        
        Args:
            character: Character to enhance
            magic_type: Type of magic (arcane, elemental, divine, dark)
            power_boost: Power level increase
        """
        super().__init__(character)
        self._magic_type = magic_type
        self._power_boost = power_boost
        
        self._magic_abilities = {
            "arcane": "arcane blast",
            "elemental": "elemental manipulation",
            "divine": "holy smite",
            "dark": "shadow bolt"
        }
    
    def get_description(self) -> str:
        """Add magical description."""
        base = super().get_description()
        return f"{base} They wield powerful {self._magic_type} magic."
    
    def get_power_level(self) -> int:
        """Increase power level."""
        return min(100, super().get_power_level() + self._power_boost)
    
    def get_abilities(self) -> List[str]:
        """Add magical ability."""
        abilities = super().get_abilities()
        new_ability = self._magic_abilities.get(self._magic_type, "magic")
        abilities.append(new_ability)
        return abilities
    
    def get_modifiers(self) -> List[str]:
        """Add magic as a modifier."""
        modifiers = super().get_modifiers()
        modifiers.append(f"{self._magic_type}_magic")
        return modifiers
    
    def perform_action(self) -> str:
        """Perform magical action."""
        base_action = super().perform_action()
        magic_ability = self._magic_abilities.get(self._magic_type, "magic")
        return f"{base_action}\n✨ {self.get_name()} channels {self._magic_type} energy and casts {magic_ability}!"


class CurseDecorator(CharacterDecorator):
    """
    ConcreteDecorator - Afflicts a character with a curse.
    
    Curses provide dark power at a cost.
    """
    
    def __init__(
        self,
        character: CharacterComponent,
        curse_name: str = "Unknown Curse",
        power_change: int = 10,
        penalty: str = "suffers in darkness"
    ):
        """
        Initialize the curse decorator.
        
        Args:
            character: Character to curse
            curse_name: Name of the curse
            power_change: Power level change (can be + or -)
            penalty: Description of the curse's penalty
        """
        super().__init__(character)
        self._curse_name = curse_name
        self._power_change = power_change
        self._penalty = penalty
    
    def get_description(self) -> str:
        """Add curse description."""
        base = super().get_description()
        return f"{base} They bear the weight of {self._curse_name}, and {self._penalty}."
    
    def get_power_level(self) -> int:
        """Modify power level."""
        new_power = super().get_power_level() + self._power_change
        return max(0, min(100, new_power))
    
    def get_abilities(self) -> List[str]:
        """Add curse ability."""
        abilities = super().get_abilities()
        abilities.append(f"curse power: {self._curse_name}")
        return abilities
    
    def get_modifiers(self) -> List[str]:
        """Add curse as modifier."""
        modifiers = super().get_modifiers()
        modifiers.append(f"cursed:{self._curse_name}")
        return modifiers
    
    def perform_action(self) -> str:
        """Perform cursed action."""
        base_action = super().perform_action()
        return f"{base_action}\n🌑 The {self._curse_name} flares, granting dark power but {self._penalty}!"


class TitleDecorator(CharacterDecorator):
    """
    ConcreteDecorator - Grants a title to a character.
    
    Titles provide prestige and minor power boosts.
    """
    
    TITLES = {
        "knight": {"prefix": "Sir", "power": 5, "ability": "knightly honor"},
        "lord": {"prefix": "Lord", "power": 8, "ability": "commanding presence"},
        "archmage": {"prefix": "Archmage", "power": 12, "ability": "supreme magic"},
        "champion": {"prefix": "Champion", "power": 10, "ability": "champion's might"},
        "shadow": {"prefix": "Shadow", "power": 7, "ability": "shadow walking"}
    }
    
    def __init__(self, character: CharacterComponent, title: str = "knight"):
        """
        Initialize the title decorator.
        
        Args:
            character: Character to grant title
            title: Type of title to grant
        """
        super().__init__(character)
        self._title = title
        self._title_info = self.TITLES.get(title, self.TITLES["knight"])
    
    def get_name(self) -> str:
        """Add title prefix to name."""
        prefix = self._title_info["prefix"]
        base_name = super().get_name()
        return f"{prefix} {base_name}"
    
    def get_description(self) -> str:
        """Add title description."""
        base = super().get_description()
        return f"{base} They hold the prestigious title of {self._title_info['prefix']}."
    
    def get_power_level(self) -> int:
        """Increase power with title."""
        return min(100, super().get_power_level() + self._title_info["power"])
    
    def get_abilities(self) -> List[str]:
        """Add title ability."""
        abilities = super().get_abilities()
        abilities.append(self._title_info["ability"])
        return abilities
    
    def get_modifiers(self) -> List[str]:
        """Add title as modifier."""
        modifiers = super().get_modifiers()
        modifiers.append(f"title:{self._title}")
        return modifiers
    
    def perform_action(self) -> str:
        """Perform action with title."""
        base_action = super().perform_action()
        return f"{base_action}\n👑 As a {self._title_info['prefix']}, they fight with {self._title_info['ability']}!"


class EquipmentDecorator(CharacterDecorator):
    """
    ConcreteDecorator - Equips a character with special equipment.
    """
    
    def __init__(
        self,
        character: CharacterComponent,
        equipment_name: str,
        equipment_type: str = "weapon",
        power_bonus: int = 8,
        special_ability: str = ""
    ):
        """
        Initialize the equipment decorator.
        
        Args:
            character: Character to equip
            equipment_name: Name of the equipment
            equipment_type: Type (weapon, armor, artifact)
            power_bonus: Power increase
            special_ability: Special ability granted
        """
        super().__init__(character)
        self._equipment_name = equipment_name
        self._equipment_type = equipment_type
        self._power_bonus = power_bonus
        self._special_ability = special_ability or f"{equipment_name} mastery"
    
    def get_description(self) -> str:
        """Add equipment description."""
        base = super().get_description()
        return f"{base} They wield the legendary {self._equipment_name}."
    
    def get_power_level(self) -> int:
        """Increase power with equipment."""
        return min(100, super().get_power_level() + self._power_bonus)
    
    def get_abilities(self) -> List[str]:
        """Add equipment ability."""
        abilities = super().get_abilities()
        abilities.append(self._special_ability)
        return abilities
    
    def get_modifiers(self) -> List[str]:
        """Add equipment as modifier."""
        modifiers = super().get_modifiers()
        modifiers.append(f"equipped:{self._equipment_name}")
        return modifiers
    
    def perform_action(self) -> str:
        """Perform action with equipment."""
        base_action = super().perform_action()
        emoji = {"weapon": "⚔️", "armor": "🛡️", "artifact": "💎"}.get(self._equipment_type, "✨")
        return f"{base_action}\n{emoji} {self._equipment_name} glows with power, unleashing {self._special_ability}!"


class BlessingDecorator(CharacterDecorator):
    """
    ConcreteDecorator - Grants divine blessing to a character.
    """
    
    def __init__(
        self,
        character: CharacterComponent,
        deity_name: str = "The Ancient Ones",
        blessing_type: str = "protection"
    ):
        """
        Initialize the blessing decorator.
        
        Args:
            character: Character to bless
            deity_name: Name of the blessing deity
            blessing_type: Type of blessing (protection, strength, wisdom)
        """
        super().__init__(character)
        self._deity = deity_name
        self._blessing_type = blessing_type
        
        self._blessing_effects = {
            "protection": {"power": 5, "ability": "divine shield"},
            "strength": {"power": 12, "ability": "divine might"},
            "wisdom": {"power": 8, "ability": "divine insight"}
        }
        self._effect = self._blessing_effects.get(blessing_type, self._blessing_effects["protection"])
    
    def get_description(self) -> str:
        """Add blessing description."""
        base = super().get_description()
        return f"{base} They are blessed by {self._deity} with {self._blessing_type}."
    
    def get_power_level(self) -> int:
        """Increase power with blessing."""
        return min(100, super().get_power_level() + self._effect["power"])
    
    def get_abilities(self) -> List[str]:
        """Add blessing ability."""
        abilities = super().get_abilities()
        abilities.append(self._effect["ability"])
        return abilities
    
    def get_modifiers(self) -> List[str]:
        """Add blessing as modifier."""
        modifiers = super().get_modifiers()
        modifiers.append(f"blessed:{self._blessing_type}")
        return modifiers
    
    def perform_action(self) -> str:
        """Perform blessed action."""
        base_action = super().perform_action()
        return f"{base_action}\n🌟 {self._deity}'s blessing manifests as {self._effect['ability']}!"


def create_enhanced_character(
    name: str,
    base_power: int = 50,
    enhancements: Optional[List[dict]] = None
) -> CharacterComponent:
    """
    Factory function to create a character with multiple enhancements.
    
    Args:
        name: Character name
        base_power: Base power level
        enhancements: List of enhancement dicts with 'type' and params
        
    Returns:
        Enhanced CharacterComponent
    """
    character = SimpleCharacter(name, base_power=base_power)
    
    if not enhancements:
        return character
    
    for enhancement in enhancements:
        etype = enhancement.get("type", "")
        
        if etype == "magic":
            character = MagicPowerDecorator(
                character,
                magic_type=enhancement.get("magic_type", "arcane"),
                power_boost=enhancement.get("power", 15)
            )
        elif etype == "curse":
            character = CurseDecorator(
                character,
                curse_name=enhancement.get("name", "Dark Curse"),
                power_change=enhancement.get("power", 10),
                penalty=enhancement.get("penalty", "suffers")
            )
        elif etype == "title":
            character = TitleDecorator(
                character,
                title=enhancement.get("title", "knight")
            )
        elif etype == "equipment":
            character = EquipmentDecorator(
                character,
                equipment_name=enhancement.get("name", "Mystic Blade"),
                equipment_type=enhancement.get("equip_type", "weapon"),
                power_bonus=enhancement.get("power", 8),
                special_ability=enhancement.get("ability", "")
            )
        elif etype == "blessing":
            character = BlessingDecorator(
                character,
                deity_name=enhancement.get("deity", "The Ancient Ones"),
                blessing_type=enhancement.get("blessing", "protection")
            )
    
    return character


# Convenience exports
__all__ = [
    'CharacterComponent',
    'SimpleCharacter',
    'CharacterDecorator',
    'MagicPowerDecorator',
    'CurseDecorator',
    'TitleDecorator',
    'EquipmentDecorator',
    'BlessingDecorator',
    'create_enhanced_character'
]
