"""
Unit Tests for Behavioral Design Patterns
=========================================
Tests for Strategy, State, and Observer patterns.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.behavioral.strategy import (
    StoryGenerator, HeroJourneyStrategy, TragedyStrategy,
    ComedyStrategy, MysteryStrategy, PlotPoint
)
from src.behavioral.state import (
    StatefulCharacter, HappyState, SadState, AngryState,
    FearfulState, DeterminedState, HopefulState, DesperateState,
    get_state
)
from src.behavioral.observer import (
    StoryEvent, EventData, EventType,
    CharacterObserver, PlotTracker, NarratorObserver,
    RelationshipManager
)
from src.core.models import Character, CharacterRole, Setting, Conflict


class TestStrategy:
    """Tests for Strategy pattern."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.protagonist = Character(
            "Hero", CharacterRole.PROTAGONIST,
            ["brave"], ["sword"], "Backstory", "Save the world"
        )
        self.antagonist = Character(
            "Villain", CharacterRole.ANTAGONIST,
            ["evil"], ["dark magic"], "Evil backstory", "Destroy all"
        )
        self.setting = Setting("Kingdom", "A magical land", "mystical", ["Castle"])
        self.conflict = Conflict("The War", "Good vs Evil", "Everything", "Defeat villain")
    
    def test_hero_journey_strategy(self):
        """Test HeroJourneyStrategy."""
        strategy = HeroJourneyStrategy()
        assert strategy.get_name() == "Hero's Journey"
        assert len(strategy.get_structure()) > 0
        assert len(strategy.get_themes()) > 0
    
    def test_tragedy_strategy(self):
        """Test TragedyStrategy."""
        strategy = TragedyStrategy()
        assert strategy.get_name() == "Tragedy"
        assert "hubris" in strategy.get_themes()
    
    def test_comedy_strategy(self):
        """Test ComedyStrategy."""
        strategy = ComedyStrategy()
        assert strategy.get_name() == "Comedy"
        assert "joy" in strategy.get_themes()
    
    def test_mystery_strategy(self):
        """Test MysteryStrategy."""
        strategy = MysteryStrategy()
        assert strategy.get_name() == "Mystery"
        assert "truth" in strategy.get_themes()
    
    def test_generator_uses_strategy(self):
        """Test StoryGenerator uses strategy."""
        generator = StoryGenerator(HeroJourneyStrategy())
        plot = generator.generate(
            self.protagonist, self.antagonist,
            self.setting, self.conflict
        )
        
        assert len(plot) > 0
        assert "Hero's Journey" in plot[0]
    
    def test_generator_can_switch_strategy(self):
        """Test generator can switch strategies."""
        generator = StoryGenerator(HeroJourneyStrategy())
        
        plot1 = generator.generate(
            self.protagonist, self.antagonist,
            self.setting, self.conflict
        )
        
        generator.strategy = TragedyStrategy()
        plot2 = generator.generate(
            self.protagonist, None,
            self.setting, self.conflict
        )
        
        assert "Hero's Journey" in plot1[0]
        assert "Tragedy" in plot2[0]
    
    def test_available_strategies(self):
        """Test getting available strategies."""
        generator = StoryGenerator()
        strategies = generator.get_available_strategies()
        
        assert "hero_journey" in strategies
        assert "tragedy" in strategies
        assert "comedy" in strategies
        assert "mystery" in strategies


class TestState:
    """Tests for State pattern."""
    
    def test_initial_state(self):
        """Test character starts with initial state."""
        char = StatefulCharacter("Hero", DeterminedState())
        assert char.state.get_name() == "determined"
    
    def test_default_state(self):
        """Test character defaults to determined."""
        char = StatefulCharacter("Hero")
        assert char.state.get_name() == "determined"
    
    def test_state_transition(self):
        """Test state can transition."""
        char = StatefulCharacter("Hero", DeterminedState())
        result = char.transition_to(AngryState())
        
        assert result is True
        assert char.state.get_name() == "angry"
    
    def test_state_history_tracked(self):
        """Test state history is tracked."""
        char = StatefulCharacter("Hero", DeterminedState())
        char.transition_to(FearfulState())
        char.transition_to(AngryState())
        
        history = char.state_history
        assert history == ["determined", "fearful", "angry"]
    
    def test_different_states_different_description(self):
        """Test different states give different descriptions."""
        char = StatefulCharacter("Hero", HappyState())
        desc1 = char.get_current_description()
        
        char.transition_to(SadState())
        desc2 = char.get_current_description()
        
        assert desc1 != desc2
        assert "joy" in desc1
        assert "sorrow" in desc2
    
    def test_power_modifiers(self):
        """Test states affect power modifier."""
        char = StatefulCharacter("Hero", DeterminedState())
        mod1 = char.get_power_modifier()
        
        char.transition_to(FearfulState())
        mod2 = char.get_power_modifier()
        
        char.transition_to(DesperateState())
        mod3 = char.get_power_modifier()
        
        assert mod1 == 1.2  # Determined
        assert mod2 == 0.7  # Fearful (reduced)
        assert mod3 == 1.4  # Desperate (high risk/reward)
    
    def test_get_state_factory(self):
        """Test get_state factory function."""
        happy = get_state("happy")
        assert isinstance(happy, HappyState)
        
        sad = get_state("sad")
        assert isinstance(sad, SadState)
        
        # Unknown defaults to determined
        unknown = get_state("unknown")
        assert isinstance(unknown, DeterminedState)


class TestObserver:
    """Tests for Observer pattern."""
    
    def test_attach_observers(self):
        """Test attaching observers."""
        event_system = StoryEvent()
        observer1 = CharacterObserver("Hero")
        observer2 = PlotTracker()
        
        event_system.attach(observer1)
        event_system.attach(observer2)
        
        assert event_system.get_observer_count() == 2
    
    def test_detach_observers(self):
        """Test detaching observers."""
        event_system = StoryEvent()
        observer = CharacterObserver("Hero")
        
        event_system.attach(observer)
        event_system.detach(observer)
        
        assert event_system.get_observer_count() == 0
    
    def test_notify_returns_responses(self):
        """Test notify returns observer responses."""
        event_system = StoryEvent()
        narrator = NarratorObserver()
        event_system.attach(narrator)
        
        responses = event_system.trigger(EventType.BATTLE_START, "Hero")
        
        assert len(responses) > 0
        assert "battle" in responses[0].lower()
    
    def test_event_history_tracked(self):
        """Test events are logged."""
        event_system = StoryEvent()
        event_system.trigger(EventType.CONFLICT_START, "Hero")
        event_system.trigger(EventType.BATTLE_START, "Hero")
        
        history = event_system.get_history()
        assert len(history) == 2
    
    def test_plot_tracker_tension(self):
        """Test PlotTracker tracks tension."""
        tracker = PlotTracker()
        event_system = StoryEvent()
        event_system.attach(tracker)
        
        initial = tracker.get_tension()
        event_system.trigger(EventType.CONFLICT_START, "Hero")
        after = tracker.get_tension()
        
        assert after > initial
    
    def test_character_observer_relationships(self):
        """Test CharacterObserver with relationships."""
        observer = CharacterObserver("Hero", {"Villain": "enemy", "Mentor": "friend"})
        
        # React to friend's death
        event = EventData(
            EventType.CHARACTER_DEATH,
            source="Unknown",
            target="Mentor"
        )
        response = observer.update(event)
        
        assert response is not None
        assert "anguish" in response.lower() or "Mentor" in response
    
    def test_relationship_manager(self):
        """Test RelationshipManager updates relationships."""
        manager = RelationshipManager()
        event_system = StoryEvent()
        event_system.attach(manager)
        
        event_system.trigger(
            EventType.CHARACTER_MEETING,
            "Hero", "Mentor",
            meeting_type="friendly"
        )
        
        affinity = manager.get_relationship("Hero", "Mentor")
        assert affinity > 50  # Increased from neutral
    
    def test_narrator_generates_narration(self):
        """Test NarratorObserver generates text."""
        narrator = NarratorObserver()
        event_system = StoryEvent()
        event_system.attach(narrator)
        
        event_system.trigger(EventType.PLOT_TWIST, "Hero", twist="Betrayal!")
        event_system.trigger(EventType.BATTLE_END, "Hero", "Villain")
        
        narration = narrator.get_full_narration()
        assert len(narration) > 0
        assert "Betrayal" in narration or "unexpected" in narration.lower()
    
    def test_observer_filters_events(self):
        """Test observers only respond to relevant events."""
        char_observer = CharacterObserver("Hero")
        
        # Character observer is interested in certain events
        assert char_observer.is_interested_in(EventType.BATTLE_START)
        assert char_observer.is_interested_in(EventType.CHARACTER_DEATH)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
