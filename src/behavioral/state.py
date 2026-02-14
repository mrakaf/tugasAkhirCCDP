"""
State Pattern Implementation
============================
Allows characters to alter behavior based on emotional state.

Pattern Components:
- State: CharacterState (abstract state)
- ConcreteState: HappyState, AngryState, FearfulState, DeterminedState
- Context: StatefulCharacter
"""

from abc import ABC, abstractmethod
from typing import List, Optional
import random


class CharacterState(ABC):
    """State interface for character emotional states."""
    
    @abstractmethod
    def get_name(self) -> str:
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        pass
    
    @abstractmethod
    def react_to_threat(self, character_name: str) -> str:
        pass
    
    @abstractmethod
    def react_to_ally(self, character_name: str, ally_name: str) -> str:
        pass
    
    @abstractmethod
    def react_to_challenge(self, character_name: str) -> str:
        pass
    
    @abstractmethod
    def speak(self, character_name: str, topic: str) -> str:
        pass
    
    @abstractmethod
    def get_action_modifier(self) -> float:
        pass
    
    def can_transition_to(self, new_state: 'CharacterState') -> bool:
        return True


class HappyState(CharacterState):
    """Happy/Joyful emotional state."""
    
    def get_name(self) -> str:
        return "happy"
    
    def get_description(self) -> str:
        return "radiating joy and optimism"
    
    def react_to_threat(self, character_name: str) -> str:
        return f"{character_name}'s smile faded slightly. 'We can resolve this peacefully.'"
    
    def react_to_ally(self, character_name: str, ally_name: str) -> str:
        return f"{character_name} greeted {ally_name} with a warm embrace."
    
    def react_to_challenge(self, character_name: str) -> str:
        return f"{character_name} faced the challenge with an eager grin."
    
    def speak(self, character_name: str, topic: str) -> str:
        return f'{character_name} spoke cheerfully about {topic}.'
    
    def get_action_modifier(self) -> float:
        return 1.1


class SadState(CharacterState):
    """Sad/Melancholic emotional state."""
    
    def get_name(self) -> str:
        return "sad"
    
    def get_description(self) -> str:
        return "weighed down by sorrow"
    
    def react_to_threat(self, character_name: str) -> str:
        return f"{character_name} barely noticed the danger, lost in grief."
    
    def react_to_ally(self, character_name: str, ally_name: str) -> str:
        return f"{character_name} offered {ally_name} a wan smile."
    
    def react_to_challenge(self, character_name: str) -> str:
        return f"{character_name} sighed heavily before facing the challenge."
    
    def speak(self, character_name: str, topic: str) -> str:
        return f'{character_name} spoke of {topic} in muted tones.'
    
    def get_action_modifier(self) -> float:
        return 0.8


class AngryState(CharacterState):
    """Angry/Furious emotional state."""
    
    def get_name(self) -> str:
        return "angry"
    
    def get_description(self) -> str:
        return "burning with barely contained fury"
    
    def react_to_threat(self, character_name: str) -> str:
        return f"{character_name}'s rage found a target. 'FINALLY!'"
    
    def react_to_ally(self, character_name: str, ally_name: str) -> str:
        return f"{character_name} barely acknowledged {ally_name}, consumed by rage."
    
    def react_to_challenge(self, character_name: str) -> str:
        return f"{character_name} attacked the challenge with furious intensity."
    
    def speak(self, character_name: str, topic: str) -> str:
        return f'{character_name} spoke of {topic} through gritted teeth.'
    
    def get_action_modifier(self) -> float:
        return 1.3


class FearfulState(CharacterState):
    """Fearful/Anxious emotional state."""
    
    def get_name(self) -> str:
        return "fearful"
    
    def get_description(self) -> str:
        return "trembling with barely suppressed terror"
    
    def react_to_threat(self, character_name: str) -> str:
        return f"Terror gripped {character_name}'s heart like an icy fist."
    
    def react_to_ally(self, character_name: str, ally_name: str) -> str:
        return f"Relief flooded {character_name} at the sight of {ally_name}."
    
    def react_to_challenge(self, character_name: str) -> str:
        return f"Despite fear, {character_name} forced themselves forward."
    
    def speak(self, character_name: str, topic: str) -> str:
        return f'{character_name} spoke of {topic} in a trembling voice.'
    
    def get_action_modifier(self) -> float:
        return 0.7


class DeterminedState(CharacterState):
    """Determined/Resolute emotional state."""
    
    def get_name(self) -> str:
        return "determined"
    
    def get_description(self) -> str:
        return "filled with unwavering resolve"
    
    def react_to_threat(self, character_name: str) -> str:
        return f"{character_name} stood firm. 'You shall not pass.'"
    
    def react_to_ally(self, character_name: str, ally_name: str) -> str:
        return f"{character_name} nodded firmly to {ally_name}. 'Together, we prevail.'"
    
    def react_to_challenge(self, character_name: str) -> str:
        return f"{character_name} faced the challenge with iron will."
    
    def speak(self, character_name: str, topic: str) -> str:
        return f'{character_name} spoke of {topic} with absolute conviction.'
    
    def get_action_modifier(self) -> float:
        return 1.2


class HopefulState(CharacterState):
    """Hopeful/Optimistic emotional state."""
    
    def get_name(self) -> str:
        return "hopeful"
    
    def get_description(self) -> str:
        return "brightened by the light of hope"
    
    def react_to_threat(self, character_name: str) -> str:
        return f"Even facing danger, {character_name} believed in a better outcome."
    
    def react_to_ally(self, character_name: str, ally_name: str) -> str:
        return f"'I knew you'd come!' {character_name} said to {ally_name}."
    
    def react_to_challenge(self, character_name: str) -> str:
        return f"'We can do this,' {character_name} said with genuine belief."
    
    def speak(self, character_name: str, topic: str) -> str:
        return f'{character_name} spoke of {topic} with quiet faith.'
    
    def get_action_modifier(self) -> float:
        return 1.15


class DesperateState(CharacterState):
    """Desperate emotional state."""
    
    def get_name(self) -> str:
        return "desperate"
    
    def get_description(self) -> str:
        return "driven to extremes by desperation"
    
    def react_to_threat(self, character_name: str) -> str:
        return f"{character_name} had nothing left to lose."
    
    def react_to_ally(self, character_name: str, ally_name: str) -> str:
        return f"'Please,' {character_name} grabbed {ally_name}. 'You're my last hope.'"
    
    def react_to_challenge(self, character_name: str) -> str:
        return f"'All or nothing,' {character_name} muttered grimly."
    
    def speak(self, character_name: str, topic: str) -> str:
        return f'{character_name} spoke of {topic} with frantic intensity.'
    
    def get_action_modifier(self) -> float:
        return 1.4


class StatefulCharacter:
    """Context class that maintains a current state."""
    
    def __init__(self, name: str, initial_state: Optional[CharacterState] = None):
        self._name = name
        self._state = initial_state or DeterminedState()
        self._state_history: List[str] = [self._state.get_name()]
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def state(self) -> CharacterState:
        return self._state
    
    @property
    def state_history(self) -> List[str]:
        return self._state_history.copy()
    
    def transition_to(self, new_state: CharacterState) -> bool:
        if self._state.can_transition_to(new_state):
            self._state = new_state
            self._state_history.append(new_state.get_name())
            return True
        return False
    
    def get_current_description(self) -> str:
        return f"{self._name} is {self._state.get_description()}."
    
    def react_to_threat(self) -> str:
        return self._state.react_to_threat(self._name)
    
    def react_to_ally(self, ally_name: str) -> str:
        return self._state.react_to_ally(self._name, ally_name)
    
    def react_to_challenge(self) -> str:
        return self._state.react_to_challenge(self._name)
    
    def speak_about(self, topic: str) -> str:
        return self._state.speak(self._name, topic)
    
    def get_power_modifier(self) -> float:
        return self._state.get_action_modifier()


def get_state(state_name: str) -> CharacterState:
    """Factory function to get state by name."""
    states = {
        "happy": HappyState,
        "sad": SadState,
        "angry": AngryState,
        "fearful": FearfulState,
        "determined": DeterminedState,
        "hopeful": HopefulState,
        "desperate": DesperateState
    }
    state_class = states.get(state_name.lower(), DeterminedState)
    return state_class()


__all__ = [
    'CharacterState', 'HappyState', 'SadState', 'AngryState',
    'FearfulState', 'DeterminedState', 'HopefulState', 'DesperateState',
    'StatefulCharacter', 'get_state'
]
