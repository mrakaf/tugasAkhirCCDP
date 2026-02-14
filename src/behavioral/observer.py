"""
Observer Pattern Implementation
===============================
Defines one-to-many dependency between story events and characters.

Pattern Components:
- Subject: StoryEvent (the observable)
- Observer: EventObserver (interface)
- ConcreteObserver: CharacterObserver, PlotTracker, RelationshipManager
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional, Callable
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime


class EventType(Enum):
    """Types of story events."""
    CHARACTER_DEATH = "character_death"
    CHARACTER_MEETING = "character_meeting"
    CONFLICT_START = "conflict_start"
    CONFLICT_RESOLVED = "conflict_resolved"
    ITEM_FOUND = "item_found"
    ITEM_LOST = "item_lost"
    PLOT_TWIST = "plot_twist"
    LOCATION_CHANGE = "location_change"
    EMOTION_CHANGE = "emotion_change"
    BATTLE_START = "battle_start"
    BATTLE_END = "battle_end"


@dataclass
class EventData:
    """Data associated with an event."""
    event_type: EventType
    source: str  # Who/what triggered the event
    target: Optional[str] = None  # Who/what is affected
    details: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.now)
    
    def describe(self) -> str:
        """Generate description of the event."""
        return f"[{self.event_type.value}] {self.source} -> {self.target or 'N/A'}"


class EventObserver(ABC):
    """
    Observer interface for story events.
    
    All observers must implement the update method
    to react to events.
    """
    
    @abstractmethod
    def update(self, event: EventData) -> Optional[str]:
        """
        Receive notification of an event.
        
        Args:
            event: The event data
            
        Returns:
            Optional narrative response to the event
        """
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        """Get observer's identifier."""
        pass
    
    def is_interested_in(self, event_type: EventType) -> bool:
        """Check if observer cares about this event type."""
        return True  # Default: interested in all events


class StoryEvent:
    """
    Subject class - Maintains list of observers and notifies them.
    
    Acts as the central event bus for story events.
    """
    
    def __init__(self):
        """Initialize the event system."""
        self._observers: List[EventObserver] = []
        self._event_history: List[EventData] = []
    
    def attach(self, observer: EventObserver) -> None:
        """
        Attach an observer.
        
        Args:
            observer: The observer to attach
        """
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach(self, observer: EventObserver) -> None:
        """
        Detach an observer.
        
        Args:
            observer: The observer to detach
        """
        if observer in self._observers:
            self._observers.remove(observer)
    
    def notify(self, event: EventData) -> List[str]:
        """
        Notify all observers of an event.
        
        Args:
            event: The event data
            
        Returns:
            List of narrative responses from observers
        """
        self._event_history.append(event)
        responses = []
        
        for observer in self._observers:
            if observer.is_interested_in(event.event_type):
                response = observer.update(event)
                if response:
                    responses.append(response)
        
        return responses
    
    def trigger(
        self,
        event_type: EventType,
        source: str,
        target: Optional[str] = None,
        **details
    ) -> List[str]:
        """
        Convenience method to create and trigger an event.
        
        Args:
            event_type: Type of event
            source: Source of the event
            target: Target of the event (optional)
            **details: Additional event details
            
        Returns:
            List of narrative responses
        """
        event = EventData(
            event_type=event_type,
            source=source,
            target=target,
            details=details
        )
        return self.notify(event)
    
    def get_history(self) -> List[EventData]:
        """Get event history."""
        return self._event_history.copy()
    
    def get_observer_count(self) -> int:
        """Get number of attached observers."""
        return len(self._observers)


class CharacterObserver(EventObserver):
    """
    ConcreteObserver - Represents a character reacting to events.
    """
    
    def __init__(self, character_name: str, relationships: Dict[str, str] = None):
        """
        Initialize character observer.
        
        Args:
            character_name: Name of the character
            relationships: Dict of name -> relationship type
        """
        self._name = character_name
        self._relationships = relationships or {}
        self._event_reactions: List[str] = []
    
    def get_name(self) -> str:
        return self._name
    
    def add_relationship(self, name: str, relation_type: str) -> None:
        """Add a relationship."""
        self._relationships[name] = relation_type
    
    def is_interested_in(self, event_type: EventType) -> bool:
        """Characters are interested in most events."""
        return event_type in [
            EventType.CHARACTER_DEATH,
            EventType.CHARACTER_MEETING,
            EventType.BATTLE_START,
            EventType.BATTLE_END,
            EventType.PLOT_TWIST,
            EventType.ITEM_FOUND
        ]
    
    def update(self, event: EventData) -> Optional[str]:
        """React to an event."""
        response = None
        
        if event.event_type == EventType.CHARACTER_DEATH:
            if event.target in self._relationships:
                relation = self._relationships[event.target]
                if relation == "friend":
                    response = f'{self._name} cried out in anguish. "No! {event.target}!"'
                elif relation == "enemy":
                    response = f'{self._name} nodded grimly. "{event.target} got what they deserved."'
                else:
                    response = f"{self._name} was shaken by {event.target}'s death."
        
        elif event.event_type == EventType.CHARACTER_MEETING:
            if event.target == self._name or event.source == self._name:
                other = event.target if event.source == self._name else event.source
                response = f"{self._name} encountered {other}."
        
        elif event.event_type == EventType.BATTLE_START:
            response = f"{self._name} prepared for battle."
        
        elif event.event_type == EventType.PLOT_TWIST:
            response = f'{self._name} gasped. "I never saw that coming!"'
        
        elif event.event_type == EventType.ITEM_FOUND:
            if event.source == self._name:
                item = event.details.get("item_name", "mysterious artifact")
                response = f'{self._name} discovered {item}. "This could change everything."'
        
        if response:
            self._event_reactions.append(response)
        
        return response
    
    def get_reactions(self) -> List[str]:
        """Get all reactions this character has had."""
        return self._event_reactions.copy()


class PlotTracker(EventObserver):
    """
    ConcreteObserver - Tracks plot progression and milestones.
    """
    
    def __init__(self):
        """Initialize plot tracker."""
        self._milestones: List[str] = []
        self._act_number = 1
        self._tension_level = 0  # 0-100
    
    def get_name(self) -> str:
        return "PlotTracker"
    
    def is_interested_in(self, event_type: EventType) -> bool:
        """Interested in plot-affecting events."""
        return event_type in [
            EventType.CONFLICT_START,
            EventType.CONFLICT_RESOLVED,
            EventType.PLOT_TWIST,
            EventType.CHARACTER_DEATH,
            EventType.BATTLE_START,
            EventType.BATTLE_END
        ]
    
    def update(self, event: EventData) -> Optional[str]:
        """Track plot progression."""
        response = None
        
        if event.event_type == EventType.CONFLICT_START:
            self._tension_level = min(100, self._tension_level + 30)
            self._milestones.append(f"ACT {self._act_number}: {event.details.get('conflict_name', 'Conflict begins')}")
            response = f"[PLOT] Tension rises ({self._tension_level}%)"
        
        elif event.event_type == EventType.CONFLICT_RESOLVED:
            self._tension_level = max(0, self._tension_level - 40)
            self._act_number += 1
            self._milestones.append(f"Conflict resolved: {event.details.get('resolution', 'Peace restored')}")
            response = f"[PLOT] Resolution achieved. Moving to Act {self._act_number}"
        
        elif event.event_type == EventType.PLOT_TWIST:
            self._tension_level = min(100, self._tension_level + 20)
            twist = event.details.get("twist", "Unexpected revelation")
            self._milestones.append(f"TWIST: {twist}")
            response = f"[PLOT] Plot twist! Tension now at {self._tension_level}%"
        
        elif event.event_type == EventType.CHARACTER_DEATH:
            self._tension_level = min(100, self._tension_level + 15)
            self._milestones.append(f"Death: {event.target}")
            response = f"[PLOT] Major character death recorded"
        
        elif event.event_type == EventType.BATTLE_START:
            self._tension_level = min(100, self._tension_level + 25)
            response = f"[PLOT] Battle begins! Tension: {self._tension_level}%"
        
        elif event.event_type == EventType.BATTLE_END:
            self._tension_level = max(0, self._tension_level - 10)
            response = f"[PLOT] Battle concluded. Tension: {self._tension_level}%"
        
        return response
    
    def get_milestones(self) -> List[str]:
        """Get all plot milestones."""
        return self._milestones.copy()
    
    def get_tension(self) -> int:
        """Get current tension level."""
        return self._tension_level
    
    def get_current_act(self) -> int:
        """Get current act number."""
        return self._act_number


class RelationshipManager(EventObserver):
    """
    ConcreteObserver - Manages and updates character relationships.
    """
    
    def __init__(self):
        """Initialize relationship manager."""
        self._relationships: Dict[str, Dict[str, int]] = {}  # name -> {other_name: affinity}
        self._relationship_log: List[str] = []
    
    def get_name(self) -> str:
        return "RelationshipManager"
    
    def _ensure_character(self, name: str) -> None:
        """Ensure character exists in relationship map."""
        if name not in self._relationships:
            self._relationships[name] = {}
    
    def _update_affinity(self, char1: str, char2: str, change: int) -> None:
        """Update affinity between two characters."""
        self._ensure_character(char1)
        self._ensure_character(char2)
        
        current = self._relationships[char1].get(char2, 50)
        new_value = max(0, min(100, current + change))
        self._relationships[char1][char2] = new_value
        self._relationships[char2][char1] = new_value
    
    def is_interested_in(self, event_type: EventType) -> bool:
        """Interested in relationship-affecting events."""
        return event_type in [
            EventType.CHARACTER_MEETING,
            EventType.CHARACTER_DEATH,
            EventType.BATTLE_END
        ]
    
    def update(self, event: EventData) -> Optional[str]:
        """Update relationships based on events."""
        response = None
        
        if event.event_type == EventType.CHARACTER_MEETING:
            self._ensure_character(event.source)
            if event.target:
                self._ensure_character(event.target)
                meeting_type = event.details.get("meeting_type", "neutral")
                
                if meeting_type == "friendly":
                    self._update_affinity(event.source, event.target, 15)
                    response = f"[RELATIONSHIP] {event.source} and {event.target}: Bond strengthened"
                elif meeting_type == "hostile":
                    self._update_affinity(event.source, event.target, -20)
                    response = f"[RELATIONSHIP] {event.source} and {event.target}: Enmity grows"
                else:
                    self._update_affinity(event.source, event.target, 5)
                    response = f"[RELATIONSHIP] {event.source} met {event.target}"
        
        elif event.event_type == EventType.CHARACTER_DEATH:
            if event.target:
                # Affect relationships of those connected to the deceased
                deceased = event.target
                if deceased in self._relationships:
                    for connected in self._relationships[deceased]:
                        affinity = self._relationships[deceased][connected]
                        if affinity > 70:  # Close relationship
                            log = f"{connected} mourns {deceased}"
                            self._relationship_log.append(log)
                    response = f"[RELATIONSHIP] Network affected by {deceased}'s death"
        
        elif event.event_type == EventType.BATTLE_END:
            allies = event.details.get("allies", [])
            for i, ally1 in enumerate(allies):
                for ally2 in allies[i+1:]:
                    self._update_affinity(ally1, ally2, 10)
            if allies:
                response = f"[RELATIONSHIP] Battle bonds formed among allies"
        
        if response:
            self._relationship_log.append(response)
        
        return response
    
    def get_relationship(self, char1: str, char2: str) -> int:
        """Get affinity between two characters."""
        self._ensure_character(char1)
        return self._relationships[char1].get(char2, 50)
    
    def describe_relationship(self, char1: str, char2: str) -> str:
        """Get description of relationship."""
        affinity = self.get_relationship(char1, char2)
        if affinity >= 80:
            return f"{char1} and {char2} are close allies"
        elif affinity >= 60:
            return f"{char1} and {char2} are friendly"
        elif affinity >= 40:
            return f"{char1} and {char2} are neutral"
        elif affinity >= 20:
            return f"{char1} and {char2} are unfriendly"
        else:
            return f"{char1} and {char2} are bitter enemies"


class NarratorObserver(EventObserver):
    """
    ConcreteObserver - Generates narrative descriptions for events.
    """
    
    def __init__(self):
        """Initialize narrator."""
        self._narration_log: List[str] = []
    
    def get_name(self) -> str:
        return "Narrator"
    
    def update(self, event: EventData) -> Optional[str]:
        """Generate narrative for events."""
        narrations = {
            EventType.CHARACTER_DEATH: lambda e: f"And so, {e.target} fell, their story reaching its tragic end.",
            EventType.BATTLE_START: lambda e: "Steel clashed against steel as battle erupted!",
            EventType.BATTLE_END: lambda e: "The dust settled, revealing the battle's conclusion.",
            EventType.PLOT_TWIST: lambda e: f"But then, the unexpected occurred: {e.details.get('twist', 'a revelation that changed everything')}",
            EventType.ITEM_FOUND: lambda e: f"A discovery of great importance: {e.details.get('item_name', 'a mysterious artifact')}!",
            EventType.LOCATION_CHANGE: lambda e: f"The scene shifted to {e.details.get('location', 'a new place')}.",
            EventType.CONFLICT_START: lambda e: "And so the conflict began, setting the stage for what was to come.",
            EventType.CONFLICT_RESOLVED: lambda e: "Peace, at last, settled over the land."
        }
        
        narrator_func = narrations.get(event.event_type)
        if narrator_func:
            narration = narrator_func(event)
            self._narration_log.append(narration)
            return narration
        
        return None
    
    def get_full_narration(self) -> str:
        """Get all narration as a single text."""
        return "\n".join(self._narration_log)


__all__ = [
    'EventType', 'EventData', 'EventObserver', 'StoryEvent',
    'CharacterObserver', 'PlotTracker', 'RelationshipManager', 'NarratorObserver'
]
