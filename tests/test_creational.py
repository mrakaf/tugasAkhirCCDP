"""
Unit Tests for Creational Design Patterns
==========================================
Tests for Abstract Factory, Builder, and Prototype patterns.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.core.models import Genre, CharacterRole
from src.creational.abstract_factory import (
    get_factory, FantasyFactory, SciFiFactory, HorrorFactory
)
from src.creational.builder import (
    EpicStoryBuilder, ShortStoryBuilder, StoryDirector
)
from src.creational.prototype import (
    prototype_registry, HeroArchetype, VillainArchetype,
    MentorArchetype, QuestPlot, TragedyPlot
)


class TestAbstractFactory:
    """Tests for Abstract Factory pattern."""
    
    def test_fantasy_factory_creates_correct_genre(self):
        """Test Fantasy factory returns correct genre."""
        factory = FantasyFactory()
        assert factory.get_genre() == Genre.FANTASY
    
    def test_scifi_factory_creates_correct_genre(self):
        """Test Sci-Fi factory returns correct genre."""
        factory = SciFiFactory()
        assert factory.get_genre() == Genre.SCIFI
    
    def test_horror_factory_creates_correct_genre(self):
        """Test Horror factory returns correct genre."""
        factory = HorrorFactory()
        assert factory.get_genre() == Genre.HORROR
    
    def test_get_factory_returns_correct_type(self):
        """Test factory getter returns correct factory."""
        fantasy = get_factory(Genre.FANTASY)
        assert isinstance(fantasy, FantasyFactory)
        
        scifi = get_factory(Genre.SCIFI)
        assert isinstance(scifi, SciFiFactory)
        
        horror = get_factory(Genre.HORROR)
        assert isinstance(horror, HorrorFactory)
    
    def test_protagonist_has_correct_role(self):
        """Test protagonist creation."""
        factory = FantasyFactory()
        protagonist = factory.create_protagonist()
        assert protagonist.role == CharacterRole.PROTAGONIST
        assert protagonist.name is not None
        assert len(protagonist.traits) > 0
    
    def test_antagonist_has_correct_role(self):
        """Test antagonist creation."""
        factory = SciFiFactory()
        antagonist = factory.create_antagonist()
        assert antagonist.role == CharacterRole.ANTAGONIST
        assert antagonist.name is not None
    
    def test_mentor_has_correct_role(self):
        """Test mentor creation."""
        factory = HorrorFactory()
        mentor = factory.create_mentor()
        assert mentor.role == CharacterRole.MENTOR
    
    def test_create_all_elements(self):
        """Test creating complete element set."""
        factory = FantasyFactory()
        elements = factory.create_all_elements()
        
        assert 'protagonist' in elements
        assert 'antagonist' in elements
        assert 'mentor' in elements
        assert 'setting' in elements
        assert 'conflict' in elements
        assert 'item' in elements
    
    def test_setting_has_features(self):
        """Test setting has features."""
        factory = FantasyFactory()
        setting = factory.create_setting()
        assert setting.name is not None
        assert len(setting.features) > 0
    
    def test_conflict_has_stakes(self):
        """Test conflict has stakes."""
        factory = SciFiFactory()
        conflict = factory.create_conflict()
        assert conflict.stakes is not None
        assert len(conflict.stakes) > 0


class TestBuilder:
    """Tests for Builder pattern."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.factory = FantasyFactory()
        self.elements = self.factory.create_all_elements()
    
    def test_epic_builder_creates_story(self):
        """Test EpicStoryBuilder creates valid story."""
        builder = EpicStoryBuilder()
        director = StoryDirector(builder)
        
        story = director.construct_full_story(
            title="Test Story",
            genre=Genre.FANTASY,
            protagonist=self.elements['protagonist'],
            antagonist=self.elements['antagonist'],
            mentor=self.elements['mentor'],
            setting=self.elements['setting'],
            conflict=self.elements['conflict'],
            item=self.elements['item']
        )
        
        assert story.metadata.title == "Test Story"
        assert story.metadata.genre == Genre.FANTASY
        assert len(story.characters) >= 2
        assert story.metadata.word_count > 0
    
    def test_short_builder_creates_story(self):
        """Test ShortStoryBuilder creates valid story."""
        builder = ShortStoryBuilder()
        director = StoryDirector(builder)
        
        story = director.construct_minimal_story(
            title="Short Test",
            genre=Genre.FANTASY,
            protagonist=self.elements['protagonist'],
            setting=self.elements['setting']
        )
        
        assert story.metadata.title == "Short Test"
        assert story.metadata.word_count > 0
    
    def test_builder_reset(self):
        """Test builder can be reset."""
        builder = EpicStoryBuilder()
        builder.set_metadata("First", Genre.FANTASY)
        builder.reset()
        
        story = builder.get_result()
        assert story.metadata.title == "Untitled Story"
    
    def test_director_can_switch_builders(self):
        """Test director works with different builders."""
        epic = EpicStoryBuilder()
        short = ShortStoryBuilder()
        director = StoryDirector(epic)
        
        story1 = director.construct_minimal_story(
            "Epic", Genre.FANTASY,
            self.elements['protagonist'],
            self.elements['setting']
        )
        
        director.builder = short
        story2 = director.construct_minimal_story(
            "Short", Genre.FANTASY,
            self.elements['protagonist'],
            self.elements['setting']
        )
        
        # Epic should have more content
        assert story1.metadata.word_count > 0
        assert story2.metadata.word_count > 0


class TestPrototype:
    """Tests for Prototype pattern."""
    
    def test_hero_archetype_clone(self):
        """Test hero archetype cloning."""
        hero = HeroArchetype("classic")
        cloned = hero.clone()
        
        assert cloned.name == hero.name
        assert cloned.hero_type == hero.hero_type
        assert cloned is not hero  # Different objects
    
    def test_villain_archetype_types(self):
        """Test different villain types."""
        tyrant = VillainArchetype("tyrant")
        mastermind = VillainArchetype("mastermind")
        tragic = VillainArchetype("tragic")
        
        assert tyrant.villain_type == "tyrant"
        assert mastermind.villain_type == "mastermind"
        assert tragic.villain_type == "tragic"
    
    def test_clone_with_variations(self):
        """Test cloning with variations."""
        hero = HeroArchetype("classic")
        character = hero.clone_with_variations(
            name="Custom Hero",
            additional_traits=["brave"],
            additional_abilities=["flying"]
        )
        
        assert character.name == "Custom Hero"
        assert "brave" in character.traits
        assert "flying" in character.abilities
    
    def test_prototype_registry_has_defaults(self):
        """Test registry has default prototypes."""
        prototypes = prototype_registry.list_prototypes()
        
        assert len(prototypes) > 0
        assert "hero_classic" in prototypes
        assert "villain_tyrant" in prototypes
        assert "plot_quest" in prototypes
    
    def test_registry_get_returns_clone(self):
        """Test registry returns clones not originals."""
        proto1 = prototype_registry.get("hero_classic")
        proto2 = prototype_registry.get("hero_classic")
        
        assert proto1 is not proto2
    
    def test_plot_prototype_clone(self):
        """Test plot prototype cloning."""
        quest = QuestPlot()
        cloned = quest.clone()
        
        assert cloned.plot_type == quest.plot_type
        assert len(cloned.phases) == len(quest.phases)
        assert cloned is not quest
    
    def test_plot_clone_with_variations(self):
        """Test plot clone with variations."""
        tragedy = TragedyPlot()
        varied = tragedy.clone_with_variations(
            additional_events=["extra event"],
            theme_override=["new theme"]
        )
        
        assert "extra event" in varied.key_events
        assert "new theme" in varied.themes


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
