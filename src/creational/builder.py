"""
Builder Pattern Implementation
==============================
Separates the construction of complex Story objects from their representation.

Pattern Components:
- Builder: StoryBuilder (abstract builder interface)
- ConcreteBuilder: EpicStoryBuilder, ShortStoryBuilder
- Director: StoryDirector (orchestrates the building process)
- Product: Story (the complex object being built)
"""

from abc import ABC, abstractmethod
from typing import List, Optional

from src.core.models import Story, StoryMetadata, Character, Setting, Conflict, Item, Genre


class StoryBuilder(ABC):
    """
    Abstract Builder interface for constructing stories.
    
    Defines all possible construction steps that can be used
    to build different story representations.
    """
    
    @abstractmethod
    def reset(self) -> None:
        """Reset the builder to start fresh."""
        pass
    
    @abstractmethod
    def set_metadata(self, title: str, genre: Genre) -> 'StoryBuilder':
        """Set story metadata."""
        pass
    
    @abstractmethod
    def add_protagonist(self, character: Character) -> 'StoryBuilder':
        """Add the main protagonist."""
        pass
    
    @abstractmethod
    def add_antagonist(self, character: Character) -> 'StoryBuilder':
        """Add the main antagonist."""
        pass
    
    @abstractmethod
    def add_supporting_character(self, character: Character) -> 'StoryBuilder':
        """Add a supporting character."""
        pass
    
    @abstractmethod
    def set_setting(self, setting: Setting) -> 'StoryBuilder':
        """Set the story setting."""
        pass
    
    @abstractmethod
    def set_conflict(self, conflict: Conflict) -> 'StoryBuilder':
        """Set the main conflict."""
        pass
    
    @abstractmethod
    def add_item(self, item: Item) -> 'StoryBuilder':
        """Add an important item."""
        pass
    
    @abstractmethod
    def build_introduction(self) -> 'StoryBuilder':
        """Build the story introduction."""
        pass
    
    @abstractmethod
    def build_rising_action(self) -> 'StoryBuilder':
        """Build the rising action."""
        pass
    
    @abstractmethod
    def build_climax(self) -> 'StoryBuilder':
        """Build the story climax."""
        pass
    
    @abstractmethod
    def build_resolution(self) -> 'StoryBuilder':
        """Build the resolution."""
        pass
    
    @abstractmethod
    def get_result(self) -> Story:
        """Get the constructed story."""
        pass


class EpicStoryBuilder(StoryBuilder):
    """
    Concrete Builder for creating epic-length stories.
    
    Creates detailed narratives with rich descriptions,
    multiple scenes per act, and elaborate character development.
    """
    
    def __init__(self):
        self.reset()
    
    def reset(self) -> None:
        """Reset the builder with a new Story instance."""
        self._story = Story()
        self._story.content = []
    
    def set_metadata(self, title: str, genre: Genre) -> 'StoryBuilder':
        """Set story metadata with pattern tracking."""
        self._story.metadata = StoryMetadata(
            title=title,
            genre=genre,
            patterns_used=["Builder", "Abstract Factory"]
        )
        return self
    
    def add_protagonist(self, character: Character) -> 'StoryBuilder':
        """Add protagonist to the story."""
        self._story.add_character(character)
        return self
    
    def add_antagonist(self, character: Character) -> 'StoryBuilder':
        """Add antagonist to the story."""
        self._story.add_character(character)
        return self
    
    def add_supporting_character(self, character: Character) -> 'StoryBuilder':
        """Add supporting character to the story."""
        self._story.add_character(character)
        return self
    
    def set_setting(self, setting: Setting) -> 'StoryBuilder':
        """Set the main setting."""
        self._story.add_setting(setting)
        return self
    
    def set_conflict(self, conflict: Conflict) -> 'StoryBuilder':
        """Set the main conflict."""
        self._story.conflict = conflict
        return self
    
    def add_item(self, item: Item) -> 'StoryBuilder':
        """Add an important item."""
        self._story.add_item(item)
        return self
    
    def build_introduction(self) -> 'StoryBuilder':
        """
        Build an elaborate introduction with world-building.
        """
        protagonist = self._story.get_protagonist()
        setting = self._story.settings[0] if self._story.settings else None
        
        intro_parts = [
            "═" * 60,
            f"ACT I: THE BEGINNING",
            "═" * 60,
            "",
            "CHAPTER 1: A World Awakens",
            "-" * 40,
        ]
        
        if setting:
            intro_parts.append(f"\n{setting.describe()}\n")
        
        if protagonist:
            intro_parts.append(f"\n{protagonist.describe()}\n")
            intro_parts.append(
                f"\nIn {setting.name if setting else 'this world'}, "
                f"{protagonist.name} began their ordinary day, unaware that fate "
                f"had extraordinary plans. {protagonist.motivation}\n"
            )
        
        # Add mentor introduction
        mentor = None
        for char in self._story.characters:
            if char.role.value == "mentor":
                mentor = char
                break
        
        if mentor:
            intro_parts.append(f"\nCHAPTER 2: The Guide Appears")
            intro_parts.append("-" * 40)
            intro_parts.append(f"\n{mentor.describe()}\n")
            intro_parts.append(
                f'\n"{protagonist.name if protagonist else "Young one"}," '
                f'{mentor.name} spoke with ancient wisdom, "your destiny awaits."\n'
            )
        
        self._story.content.append("\n".join(intro_parts))
        return self
    
    def build_rising_action(self) -> 'StoryBuilder':
        """
        Build the rising action with conflict introduction.
        """
        protagonist = self._story.get_protagonist()
        antagonist = self._story.get_antagonist()
        conflict = self._story.conflict
        item = self._story.items[0] if self._story.items else None
        
        rising_parts = [
            "",
            "═" * 60,
            "ACT II: THE JOURNEY",
            "═" * 60,
            "",
            "CHAPTER 3: Shadows Gather",
            "-" * 40,
        ]
        
        if conflict:
            rising_parts.append(f"\n{conflict.describe()}\n")
        
        if antagonist:
            rising_parts.append(f"\nCHAPTER 4: The Enemy Revealed")
            rising_parts.append("-" * 40)
            rising_parts.append(f"\n{antagonist.describe()}\n")
            rising_parts.append(
                f"\n{antagonist.name}'s presence loomed over the land like a dark cloud. "
                f"{antagonist.motivation}\n"
            )
        
        if item:
            rising_parts.append(f"\nCHAPTER 5: The Key to Victory")
            rising_parts.append("-" * 40)
            rising_parts.append(f"\n{item.describe()}\n")
            if protagonist:
                rising_parts.append(
                    f"\n{protagonist.name} realized that this artifact might be "
                    f"the only hope against the encroaching darkness.\n"
                )
        
        # Character development through trials
        if protagonist:
            rising_parts.append(f"\nCHAPTER 6: Trials of Growth")
            rising_parts.append("-" * 40)
            rising_parts.append(
                f"\nThrough countless challenges, {protagonist.name} grew stronger. "
                f"The abilities of {', '.join(protagonist.abilities[:2])} "
                f"became sharper with each passing day. "
                f"The traits of being {', '.join(protagonist.traits)} "
                f"were tested but never broken.\n"
            )
        
        self._story.content.append("\n".join(rising_parts))
        return self
    
    def build_climax(self) -> 'StoryBuilder':
        """
        Build the climactic confrontation.
        """
        protagonist = self._story.get_protagonist()
        antagonist = self._story.get_antagonist()
        setting = self._story.settings[0] if self._story.settings else None
        
        climax_parts = [
            "",
            "═" * 60,
            "ACT III: THE CONFRONTATION",
            "═" * 60,
            "",
            "CHAPTER 7: The Final Battle",
            "-" * 40,
        ]
        
        if setting and setting.features:
            location = setting.features[-1]
            climax_parts.append(f"\nThe final confrontation would take place at {location}.\n")
        
        if protagonist and antagonist:
            climax_parts.append(
                f"\n{protagonist.name} stood face to face with {antagonist.name}. "
                f"The air crackled with tension and power.\n"
            )
            climax_parts.append(
                f'\n"{antagonist.name}!" {protagonist.name} called out, voice steady despite '
                f"the fear. \"Your reign of terror ends today!\"\n"
            )
            climax_parts.append(
                f"\n{antagonist.name} laughed, a sound that seemed to darken the very air. "
                f'"You cannot comprehend what I am, what I will become. '
                f'{antagonist.motivation}"\n'
            )
            climax_parts.append(
                f"\nThe battle that followed would be spoken of for generations. "
                f"{protagonist.name} unleashed the full power of {protagonist.abilities[0] if protagonist.abilities else 'their inner strength'}, "
                f"while {antagonist.name} countered with {antagonist.abilities[0] if antagonist.abilities else 'terrible might'}.\n"
            )
        
        self._story.content.append("\n".join(climax_parts))
        return self
    
    def build_resolution(self) -> 'StoryBuilder':
        """
        Build the resolution and epilogue.
        """
        protagonist = self._story.get_protagonist()
        antagonist = self._story.get_antagonist()
        setting = self._story.settings[0] if self._story.settings else None
        conflict = self._story.conflict
        
        resolution_parts = [
            "",
            "CHAPTER 8: Victory and Aftermath",
            "-" * 40,
        ]
        
        if protagonist and antagonist:
            resolution_parts.append(
                f"\nIn the end, it was the purity of {protagonist.name}'s heart and "
                f"the strength of their conviction that prevailed. {antagonist.name} "
                f"was defeated, their dark power shattered.\n"
            )
        
        if conflict:
            resolution_parts.append(
                f"\nThe threat of {conflict.title} was ended. {conflict.resolution_hint}\n"
            )
        
        resolution_parts.extend([
            "",
            "═" * 60,
            "EPILOGUE",
            "═" * 60,
            "",
        ])
        
        if protagonist and setting:
            resolution_parts.append(
                f"\n{setting.name} began to heal. {protagonist.name} looked out over "
                f"the land they had saved, knowing that while this chapter had ended, "
                f"their story was far from over.\n"
            )
            resolution_parts.append(
                f'\n"The journey continues," {protagonist.name} whispered to the wind. '
                f'"But for now, let there be peace."\n'
            )
        
        resolution_parts.append("\n" + "═" * 60)
        resolution_parts.append("THE END")
        resolution_parts.append("═" * 60)
        
        self._story.content.append("\n".join(resolution_parts))
        
        # Update word count
        total_text = " ".join(self._story.content)
        self._story.metadata.word_count = len(total_text.split())
        
        return self
    
    def get_result(self) -> Story:
        """Return the completed story."""
        story = self._story
        self.reset()  # Reset for potential reuse
        return story


class ShortStoryBuilder(StoryBuilder):
    """
    Concrete Builder for creating short, concise stories.
    
    Creates compact narratives with essential elements only,
    suitable for quick reads or summaries.
    """
    
    def __init__(self):
        self.reset()
    
    def reset(self) -> None:
        """Reset the builder with a new Story instance."""
        self._story = Story()
        self._story.content = []
    
    def set_metadata(self, title: str, genre: Genre) -> 'StoryBuilder':
        """Set story metadata."""
        self._story.metadata = StoryMetadata(
            title=title,
            genre=genre,
            patterns_used=["Builder"]
        )
        return self
    
    def add_protagonist(self, character: Character) -> 'StoryBuilder':
        """Add protagonist."""
        self._story.add_character(character)
        return self
    
    def add_antagonist(self, character: Character) -> 'StoryBuilder':
        """Add antagonist."""
        self._story.add_character(character)
        return self
    
    def add_supporting_character(self, character: Character) -> 'StoryBuilder':
        """Add supporting character."""
        self._story.add_character(character)
        return self
    
    def set_setting(self, setting: Setting) -> 'StoryBuilder':
        """Set setting."""
        self._story.add_setting(setting)
        return self
    
    def set_conflict(self, conflict: Conflict) -> 'StoryBuilder':
        """Set conflict."""
        self._story.conflict = conflict
        return self
    
    def add_item(self, item: Item) -> 'StoryBuilder':
        """Add item."""
        self._story.add_item(item)
        return self
    
    def build_introduction(self) -> 'StoryBuilder':
        """Build a brief introduction."""
        protagonist = self._story.get_protagonist()
        setting = self._story.settings[0] if self._story.settings else None
        
        intro = f"In {setting.name if setting else 'a distant land'}, " \
                f"{protagonist.name if protagonist else 'a hero'} began a journey " \
                f"that would change everything."
        
        self._story.content.append(intro)
        return self
    
    def build_rising_action(self) -> 'StoryBuilder':
        """Build brief rising action."""
        conflict = self._story.conflict
        antagonist = self._story.get_antagonist()
        
        rising = f"The threat of {conflict.title if conflict else 'darkness'} loomed. "
        if antagonist:
            rising += f"{antagonist.name} stood in the way of all that was good."
        
        self._story.content.append(rising)
        return self
    
    def build_climax(self) -> 'StoryBuilder':
        """Build brief climax."""
        protagonist = self._story.get_protagonist()
        antagonist = self._story.get_antagonist()
        
        climax = f"The final battle commenced. "
        if protagonist and antagonist:
            climax += f"{protagonist.name} faced {antagonist.name} with unwavering courage."
        
        self._story.content.append(climax)
        return self
    
    def build_resolution(self) -> 'StoryBuilder':
        """Build brief resolution."""
        protagonist = self._story.get_protagonist()
        
        resolution = "Light triumphed over darkness. "
        if protagonist:
            resolution += f"{protagonist.name} emerged victorious, " \
                         f"forever remembered as a legend."
        
        self._story.content.append(resolution)
        
        # Update word count
        total_text = " ".join(self._story.content)
        self._story.metadata.word_count = len(total_text.split())
        
        return self
    
    def get_result(self) -> Story:
        """Return the completed story."""
        story = self._story
        self.reset()
        return story


class StoryDirector:
    """
    Director class that orchestrates the story building process.
    
    The director knows the order of building steps and can create
    different story variations using the same builder interface.
    """
    
    def __init__(self, builder: StoryBuilder):
        """
        Initialize with a builder.
        
        Args:
            builder: The StoryBuilder to use for construction
        """
        self._builder = builder
    
    @property
    def builder(self) -> StoryBuilder:
        """Get the current builder."""
        return self._builder
    
    @builder.setter
    def builder(self, builder: StoryBuilder) -> None:
        """Set a new builder."""
        self._builder = builder
    
    def construct_full_story(
        self,
        title: str,
        genre: Genre,
        protagonist: Character,
        antagonist: Character,
        mentor: Optional[Character],
        setting: Setting,
        conflict: Conflict,
        item: Item
    ) -> Story:
        """
        Construct a complete story with all elements.
        
        Args:
            title: Story title
            genre: Story genre
            protagonist: Main hero
            antagonist: Main villain
            mentor: Guide/mentor character (optional)
            setting: Story setting
            conflict: Main conflict
            item: Important item
            
        Returns:
            The completed Story object
        """
        self._builder.reset()
        
        # Set up the story elements
        self._builder.set_metadata(title, genre)
        self._builder.add_protagonist(protagonist)
        self._builder.add_antagonist(antagonist)
        
        if mentor:
            self._builder.add_supporting_character(mentor)
        
        self._builder.set_setting(setting)
        self._builder.set_conflict(conflict)
        self._builder.add_item(item)
        
        # Build the story structure
        self._builder.build_introduction()
        self._builder.build_rising_action()
        self._builder.build_climax()
        self._builder.build_resolution()
        
        return self._builder.get_result()
    
    def construct_minimal_story(
        self,
        title: str,
        genre: Genre,
        protagonist: Character,
        setting: Setting
    ) -> Story:
        """
        Construct a minimal story with only essential elements.
        
        Args:
            title: Story title
            genre: Story genre
            protagonist: Main character
            setting: Story setting
            
        Returns:
            The completed Story object
        """
        self._builder.reset()
        
        self._builder.set_metadata(title, genre)
        self._builder.add_protagonist(protagonist)
        self._builder.set_setting(setting)
        
        self._builder.build_introduction()
        self._builder.build_resolution()
        
        return self._builder.get_result()


# Convenience exports
__all__ = [
    'StoryBuilder',
    'EpicStoryBuilder',
    'ShortStoryBuilder',
    'StoryDirector'
]
