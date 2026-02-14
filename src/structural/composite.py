"""
Composite Pattern Implementation
================================
Composes story elements into tree structures.

Pattern Components:
- Component: NarrativeElement (abstract base)
- Leaf: Event, Dialogue, Description
- Composite: Scene, Chapter, Act
"""

from abc import ABC, abstractmethod
from typing import List, Iterator, Optional
from dataclasses import dataclass, field




class NarrativeElement(ABC):
    """
    Component interface for the Composite pattern.
    
    All narrative elements (both leaf and composite) implement
    this interface, allowing uniform treatment.
    """
    
    @abstractmethod
    def render(self, indent: int = 0) -> str:
        """
        Render this element as text.
        
        Args:
            indent: Indentation level for formatting
            
        Returns:
            String representation of this element
        """
        pass
    
    @abstractmethod
    def get_word_count(self) -> int:
        """
        Get the total word count of this element.
        
        Returns:
            Number of words in this element (and children)
        """
        pass
    
    @abstractmethod
    def get_depth(self) -> int:
        """
        Get the depth of this element in the tree.
        
        Returns:
            Depth of the deepest nested element
        """
        pass
    
    def is_composite(self) -> bool:
        """Check if this element is a composite."""
        return False


# ==================== LEAF ELEMENTS ====================

@dataclass
class Event(NarrativeElement):
    """
    Leaf element representing a story event.
    
    An atomic narrative unit describing something that happens.
    """
    
    description: str
    importance: str = "normal"  # minor, normal, major, critical
    characters_involved: List[str] = field(default_factory=list)
    
    def render(self, indent: int = 0) -> str:
        """Render the event."""
        prefix = "  " * indent
        chars = ", ".join(self.characters_involved) if self.characters_involved else "unknown"
        
        importance_marker = {
            "minor": "",
            "normal": "",
            "major": "★ ",
            "critical": "★★★ "
        }.get(self.importance, "")
        
        return f"{prefix}{importance_marker}{self.description}"
    
    def get_word_count(self) -> int:
        """Get word count of the description."""
        return len(self.description.split())
    
    def get_depth(self) -> int:
        """Leaf has depth 0."""
        return 0


@dataclass
class Dialogue(NarrativeElement):
    """
    Leaf element representing character dialogue.
    
    Contains speech from a character.
    """
    
    speaker: str
    text: str
    emotion: str = "neutral"
    action: str = ""  # Optional action while speaking
    
    def render(self, indent: int = 0) -> str:
        """Render the dialogue."""
        prefix = "  " * indent
        
        emotion_indicators = {
            "neutral": "",
            "happy": "😊 ",
            "sad": "😢 ",
            "angry": "😠 ",
            "fearful": "😨 ",
            "determined": "💪 "
        }
        
        emotion_mark = emotion_indicators.get(self.emotion, "")
        action_part = f" *{self.action}*" if self.action else ""
        
        return f'{prefix}{emotion_mark}{self.speaker}{action_part}: "{self.text}"'
    
    def get_word_count(self) -> int:
        """Get word count of the dialogue."""
        return len(self.text.split()) + 1  # +1 for speaker name
    
    def get_depth(self) -> int:
        """Leaf has depth 0."""
        return 0


@dataclass
class Description(NarrativeElement):
    """
    Leaf element representing narrative description.
    
    Prose that sets the scene or describes the environment.
    """
    
    text: str
    description_type: str = "narrative"  # narrative, setting, action, thought
    
    def render(self, indent: int = 0) -> str:
        """Render the description."""
        prefix = "  " * indent
        
        type_formats = {
            "narrative": "{text}",
            "setting": "🌍 {text}",
            "action": "⚔️ {text}",
            "thought": "💭 {text}"
        }
        
        format_str = type_formats.get(self.description_type, "{text}")
        return prefix + format_str.format(text=self.text)
    
    def get_word_count(self) -> int:
        """Get word count of the description."""
        return len(self.text.split())
    
    def get_depth(self) -> int:
        """Leaf has depth 0."""
        return 0


# ==================== COMPOSITE ELEMENTS ====================

class NarrativeComposite(NarrativeElement):
    """
    Base class for composite narrative elements.
    
    Can contain other narrative elements (both leaves and composites).
    """
    
    def __init__(self, title: str = ""):
        """
        Initialize the composite.
        
        Args:
            title: Title of this narrative section
        """
        self.title = title
        self._children: List[NarrativeElement] = []
    
    def add(self, element: NarrativeElement) -> 'NarrativeComposite':
        """
        Add a child element.
        
        Args:
            element: The element to add
            
        Returns:
            Self for method chaining
        """
        self._children.append(element)
        return self
    
    def remove(self, element: NarrativeElement) -> bool:
        """
        Remove a child element.
        
        Args:
            element: The element to remove
            
        Returns:
            True if removed, False if not found
        """
        try:
            self._children.remove(element)
            return True
        except ValueError:
            return False
    
    def get_children(self) -> List[NarrativeElement]:
        """Get all child elements."""
        return self._children.copy()
    
    def __iter__(self) -> Iterator[NarrativeElement]:
        """Iterate over children."""
        return iter(self._children)
    
    def __len__(self) -> int:
        """Get number of direct children."""
        return len(self._children)
    
    def is_composite(self) -> bool:
        """Return True as this is a composite."""
        return True
    
    def get_word_count(self) -> int:
        """Get total word count including all children."""
        count = len(self.title.split()) if self.title else 0
        for child in self._children:
            count += child.get_word_count()
        return count
    
    def get_depth(self) -> int:
        """Get the depth of the deepest child + 1."""
        if not self._children:
            return 1
        return 1 + max(child.get_depth() for child in self._children)
    
    @abstractmethod
    def render(self, indent: int = 0) -> str:
        """Render this composite and all children."""
        pass


class Scene(NarrativeComposite):
    """
    Composite representing a scene in the story.
    
    Contains events, dialogue, and descriptions.
    """
    
    def __init__(self, title: str = "", location: str = ""):
        """
        Initialize the scene.
        
        Args:
            title: Scene title
            location: Where the scene takes place
        """
        super().__init__(title)
        self.location = location
    
    def render(self, indent: int = 0) -> str:
        """Render the scene with all its elements."""
        prefix = "  " * indent
        lines = []
        
        # Scene header
        if self.title:
            lines.append(f"{prefix}--- {self.title} ---")
        if self.location:
            lines.append(f"{prefix}[Location: {self.location}]")
        
        lines.append("")
        
        # Render all children
        for child in self._children:
            lines.append(child.render(indent + 1))
        
        lines.append("")
        
        return "\n".join(lines)


class Chapter(NarrativeComposite):
    """
    Composite representing a chapter in the story.
    
    Contains scenes.
    """
    
    def __init__(self, number: int, title: str = ""):
        """
        Initialize the chapter.
        
        Args:
            number: Chapter number
            title: Chapter title
        """
        super().__init__(title)
        self.number = number
    
    def render(self, indent: int = 0) -> str:
        """Render the chapter with all its scenes."""
        prefix = "  " * indent
        lines = []
        
        # Chapter header
        header = f"CHAPTER {self.number}"
        if self.title:
            header += f": {self.title}"
        
        lines.append(f"{prefix}{header}")
        lines.append(f"{prefix}" + "-" * len(header))
        lines.append("")
        
        # Render all children (scenes)
        for child in self._children:
            lines.append(child.render(indent))
        
        return "\n".join(lines)


class Act(NarrativeComposite):
    """
    Composite representing an act in the story.
    
    Contains chapters.
    """
    
    def __init__(self, number: int, title: str = ""):
        """
        Initialize the act.
        
        Args:
            number: Act number
            title: Act title
        """
        super().__init__(title)
        self.number = number
    
    def render(self, indent: int = 0) -> str:
        """Render the act with all its chapters."""
        prefix = "  " * indent
        lines = []
        
        # Act header
        roman_numerals = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}
        roman = roman_numerals.get(self.number, str(self.number))
        
        header = f"ACT {roman}"
        if self.title:
            header += f": {self.title}"
        
        lines.append(f"{prefix}{'═' * 60}")
        lines.append(f"{prefix}{header}")
        lines.append(f"{prefix}{'═' * 60}")
        lines.append("")
        
        # Render all children (chapters)
        for child in self._children:
            lines.append(child.render(indent))
        
        return "\n".join(lines)


class StoryStructure(NarrativeComposite):
    """
    Top-level composite representing the entire story.
    
    Contains acts.
    """
    
    def __init__(self, title: str = "Untitled Story"):
        """
        Initialize the story structure.
        
        Args:
            title: Story title
        """
        super().__init__(title)
    
    def render(self, indent: int = 0) -> str:
        """Render the complete story."""
        lines = []
        
        # Story title
        lines.append("╔" + "═" * 58 + "╗")
        lines.append("║" + self.title.center(58) + "║")
        lines.append("╚" + "═" * 58 + "╝")
        lines.append("")
        
        # Render all acts
        for child in self._children:
            lines.append(child.render(indent))
        
        # End marker
        lines.append("")
        lines.append("═" * 60)
        lines.append("THE END".center(60))
        lines.append("═" * 60)
        
        return "\n".join(lines)
    
    def get_statistics(self) -> dict:
        """
        Get statistics about the story structure.
        
        Returns:
            Dictionary with counts of various elements
        """
        stats = {
            "acts": 0,
            "chapters": 0,
            "scenes": 0,
            "events": 0,
            "dialogues": 0,
            "descriptions": 0,
            "word_count": self.get_word_count(),
            "depth": self.get_depth()
        }
        
        def count_elements(element: NarrativeElement):
            if isinstance(element, Act):
                stats["acts"] += 1
            elif isinstance(element, Chapter):
                stats["chapters"] += 1
            elif isinstance(element, Scene):
                stats["scenes"] += 1
            elif isinstance(element, Event):
                stats["events"] += 1
            elif isinstance(element, Dialogue):
                stats["dialogues"] += 1
            elif isinstance(element, Description):
                stats["descriptions"] += 1
            
            if hasattr(element, '_children'):
                for child in element._children:
                    count_elements(child)
        
        count_elements(self)
        return stats


# Factory function for easy composite creation
def create_scene_from_elements(
    title: str,
    location: str,
    elements: List[dict]
) -> Scene:
    """
    Factory function to create a scene from element dictionaries.
    
    Args:
        title: Scene title
        location: Scene location
        elements: List of element dictionaries with 'type' and content
        
    Returns:
        Populated Scene object
    """
    scene = Scene(title, location)
    
    for elem in elements:
        elem_type = elem.get("type", "description")
        
        if elem_type == "event":
            scene.add(Event(
                description=elem.get("description", ""),
                importance=elem.get("importance", "normal"),
                characters_involved=elem.get("characters", [])
            ))
        elif elem_type == "dialogue":
            scene.add(Dialogue(
                speaker=elem.get("speaker", "Unknown"),
                text=elem.get("text", ""),
                emotion=elem.get("emotion", "neutral"),
                action=elem.get("action", "")
            ))
        elif elem_type == "description":
            scene.add(Description(
                text=elem.get("text", ""),
                description_type=elem.get("desc_type", "narrative")
            ))
    
    return scene


# Convenience exports
__all__ = [
    'NarrativeElement',
    'Event',
    'Dialogue', 
    'Description',
    'NarrativeComposite',
    'Scene',
    'Chapter',
    'Act',
    'StoryStructure',
    'create_scene_from_elements'
]
