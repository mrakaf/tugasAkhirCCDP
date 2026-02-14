"""
Unit Tests for Structural Design Patterns
=========================================
Tests for Composite, Decorator, and Bridge patterns.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.structural.composite import (
    StoryStructure, Act, Chapter, Scene,
    Event, Dialogue, Description,
    create_scene_from_elements
)
from src.structural.decorator import (
    SimpleCharacter, CharacterDecorator,
    MagicPowerDecorator, CurseDecorator, TitleDecorator,
    EquipmentDecorator, BlessingDecorator,
    create_enhanced_character
)
from src.structural.bridge import (
    TextOutput, HTMLOutput, JSONOutput,
    DetailedRenderer, SummaryRenderer, OutlineRenderer
)
from src.core.models import Story, StoryMetadata, Character, CharacterRole, Genre


class TestComposite:
    """Tests for Composite pattern."""
    
    def test_event_is_leaf(self):
        """Test Event is a leaf node."""
        event = Event("Something happened", "major", ["Hero"])
        assert not event.is_composite()
        assert event.get_depth() == 0
    
    def test_dialogue_is_leaf(self):
        """Test Dialogue is a leaf node."""
        dialogue = Dialogue("Hero", "Hello!", "happy")
        assert not dialogue.is_composite()
        assert dialogue.get_depth() == 0
    
    def test_description_is_leaf(self):
        """Test Description is a leaf node."""
        desc = Description("The sun rose.", "setting")
        assert not desc.is_composite()
    
    def test_scene_is_composite(self):
        """Test Scene is a composite."""
        scene = Scene("Test Scene", "Location")
        assert scene.is_composite()
    
    def test_composite_can_add_children(self):
        """Test adding children to composite."""
        scene = Scene("Test", "Loc")
        scene.add(Event("Event 1"))
        scene.add(Dialogue("A", "Hi"))
        
        assert len(scene) == 2
    
    def test_composite_depth_increases(self):
        """Test depth calculation."""
        story = StoryStructure("Test")
        act = Act(1, "Act 1")
        chapter = Chapter(1, "Chapter 1")
        scene = Scene("Scene 1")
        
        scene.add(Event("Event"))
        chapter.add(scene)
        act.add(chapter)
        story.add(act)
        
        assert story.get_depth() == 4  # Story -> Act -> Chapter -> Scene -> Event
    
    def test_word_count_aggregation(self):
        """Test word count aggregates from children."""
        scene = Scene("Test Scene")
        scene.add(Description("One two three"))  # 3 words
        scene.add(Dialogue("Speaker", "Four five"))  # 2 + 1 words
        
        # Words from title + children
        assert scene.get_word_count() > 0
    
    def test_statistics_counting(self):
        """Test get_statistics counts elements."""
        story = StoryStructure("Test")
        act = Act(1)
        chapter = Chapter(1)
        scene = Scene("S")
        
        scene.add(Event("E"))
        scene.add(Dialogue("A", "B"))
        scene.add(Description("D"))
        chapter.add(scene)
        act.add(chapter)
        story.add(act)
        
        stats = story.get_statistics()
        assert stats["acts"] == 1
        assert stats["chapters"] == 1
        assert stats["scenes"] == 1
        assert stats["events"] == 1
        assert stats["dialogues"] == 1
        assert stats["descriptions"] == 1
    
    def test_create_scene_from_elements(self):
        """Test scene factory function."""
        elements = [
            {"type": "event", "description": "Event happened"},
            {"type": "dialogue", "speaker": "A", "text": "Hi"},
            {"type": "description", "text": "Desc"}
        ]
        
        scene = create_scene_from_elements("Test", "Loc", elements)
        assert len(scene) == 3


class TestDecorator:
    """Tests for Decorator pattern."""
    
    def test_simple_character_base_values(self):
        """Test SimpleCharacter has base values."""
        char = SimpleCharacter("Hero", "A hero", base_power=50)
        assert char.get_name() == "Hero"
        assert char.get_power_level() == 50
        assert len(char.get_modifiers()) == 0
    
    def test_magic_decorator_adds_power(self):
        """Test MagicPowerDecorator increases power."""
        base = SimpleCharacter("Hero", base_power=50)
        enhanced = MagicPowerDecorator(base, "arcane", 15)
        
        assert enhanced.get_power_level() == 65
        assert "arcane_magic" in enhanced.get_modifiers()
    
    def test_title_decorator_changes_name(self):
        """Test TitleDecorator adds prefix."""
        base = SimpleCharacter("Hero")
        titled = TitleDecorator(base, "knight")
        
        assert titled.get_name() == "Sir Hero"
    
    def test_curse_decorator(self):
        """Test CurseDecorator works."""
        base = SimpleCharacter("Hero", base_power=50)
        cursed = CurseDecorator(base, "Dark Mark", 10, "feels pain")
        
        assert cursed.get_power_level() == 60
        assert "cursed:Dark Mark" in cursed.get_modifiers()
    
    def test_equipment_decorator(self):
        """Test EquipmentDecorator adds item."""
        base = SimpleCharacter("Hero", base_power=50)
        equipped = EquipmentDecorator(base, "Sword of Light", "weapon", 10)
        
        assert equipped.get_power_level() == 60
        assert "equipped:Sword of Light" in equipped.get_modifiers()
    
    def test_decorators_can_stack(self):
        """Test multiple decorators stack correctly."""
        char = SimpleCharacter("Hero", base_power=40)
        char = TitleDecorator(char, "knight")       # +5
        char = MagicPowerDecorator(char, "arcane")  # +15
        char = EquipmentDecorator(char, "Sword", power_bonus=10)  # +10
        
        assert char.get_power_level() == 70
        assert len(char.get_modifiers()) == 3
        assert char.get_name() == "Sir Hero"
    
    def test_power_clamped_to_100(self):
        """Test power doesn't exceed 100."""
        char = SimpleCharacter("Hero", base_power=90)
        char = MagicPowerDecorator(char, "arcane", 50)
        
        assert char.get_power_level() == 100
    
    def test_create_enhanced_character_factory(self):
        """Test factory function."""
        enhancements = [
            {"type": "magic", "magic_type": "elemental"},
            {"type": "title", "title": "archmage"}
        ]
        
        char = create_enhanced_character("Test", 50, enhancements)
        assert "Archmage" in char.get_name()
        assert len(char.get_modifiers()) == 2


class TestBridge:
    """Tests for Bridge pattern."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.story = Story(
            metadata=StoryMetadata(
                title="Test Story",
                genre=Genre.FANTASY,
                word_count=100,
                patterns_used=["Test"]
            ),
            characters=[
                Character("Hero", CharacterRole.PROTAGONIST, ["brave"]),
                Character("Villain", CharacterRole.ANTAGONIST, ["evil"])
            ]
        )
    
    def test_text_output_format(self):
        """Test TextOutput formatting."""
        output = TextOutput()
        
        title = output.format_title("Test")
        assert "Test" in title
        assert "═" in title
        
        assert output.get_file_extension() == ".txt"
    
    def test_html_output_format(self):
        """Test HTMLOutput formatting."""
        output = HTMLOutput()
        
        title = output.format_title("Test")
        assert "<h1>" in title
        
        assert output.get_file_extension() == ".html"
    
    def test_json_output_format(self):
        """Test JSONOutput formatting."""
        output = JSONOutput()
        
        title = output.format_title("Test")
        assert "title" in title
        
        assert output.get_file_extension() == ".json"
    
    def test_detailed_renderer(self):
        """Test DetailedRenderer produces output."""
        renderer = DetailedRenderer(TextOutput())
        result = renderer.render(self.story)
        
        assert "Test Story" in result
        assert "Hero" in result
    
    def test_summary_renderer(self):
        """Test SummaryRenderer produces output."""
        renderer = SummaryRenderer(TextOutput())
        result = renderer.render(self.story)
        
        assert "Summary" in result
        assert "Test Story" in result
    
    def test_outline_renderer(self):
        """Test OutlineRenderer produces output."""
        renderer = OutlineRenderer(TextOutput())
        result = renderer.render(self.story)
        
        assert "Outline" in result
    
    def test_can_switch_formats(self):
        """Test renderer can switch output formats."""
        renderer = DetailedRenderer(TextOutput())
        text_result = renderer.render(self.story)
        
        renderer.format = HTMLOutput()
        html_result = renderer.render(self.story)
        
        assert "═" in text_result  # Text uses box characters
        assert "<html" in html_result  # HTML uses tags
    
    def test_html_wrap_document(self):
        """Test HTML wraps content in full document."""
        output = HTMLOutput()
        content = output.format_paragraph("Test content")
        wrapped = output.wrap_document(content, "Title")
        
        assert "<!DOCTYPE html>" in wrapped
        assert "<head>" in wrapped
        assert "<body>" in wrapped
        assert "Title" in wrapped


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
