"""
Story Engine - Core Integration
================================
Main engine that integrates all design patterns.
"""

from typing import Optional, List
import random

from src.creational.abstract_factory import get_factory, StoryElementFactory
from src.creational.builder import EpicStoryBuilder, ShortStoryBuilder, StoryDirector
from src.creational.prototype import prototype_registry, HeroArchetype, VillainArchetype
from src.structural.composite import StoryStructure, Act, Chapter, Scene, Event, Dialogue, Description
from src.structural.decorator import SimpleCharacter, MagicPowerDecorator, TitleDecorator, EquipmentDecorator
from src.structural.bridge import DetailedRenderer, SummaryRenderer, TextOutput, HTMLOutput, JSONOutput
from src.behavioral.strategy import StoryGenerator, HeroJourneyStrategy, TragedyStrategy, ComedyStrategy
from src.behavioral.state import StatefulCharacter, DeterminedState, AngryState, FearfulState
from src.behavioral.observer import StoryEvent, CharacterObserver, PlotTracker, NarratorObserver, EventType
from src.core.models import Story, Genre


class ProceduralStoryEngine:
    """
    Main engine integrating all design patterns.
    
    Demonstrates:
    - Abstract Factory: Theme-based element creation
    - Builder: Step-by-step story construction
    - Prototype: Character archetype cloning
    - Composite: Story structure hierarchy
    - Decorator: Character enhancement
    - Bridge: Output format abstraction
    - Strategy: Plot generation algorithms
    - State: Character emotional states
    - Observer: Event-driven reactions
    """
    
    def __init__(self, genre: Genre = Genre.FANTASY):
        """Initialize engine with a genre."""
        self.genre = genre
        self.factory = get_factory(genre)
        self.event_system = StoryEvent()
        self.plot_tracker = PlotTracker()
        self.narrator = NarratorObserver()
        
        # Attach observers
        self.event_system.attach(self.plot_tracker)
        self.event_system.attach(self.narrator)
    
    def generate_complete_story(self, title: str = None) -> Story:
        """
        Generate a complete story using all patterns.
        
        Returns:
            Complete Story object
        """
        # 1. ABSTRACT FACTORY - Create themed elements
        elements = self.factory.create_all_elements()
        protagonist = elements['protagonist']
        antagonist = elements['antagonist']
        mentor = elements['mentor']
        setting = elements['setting']
        conflict = elements['conflict']
        item = elements['item']
        
        # 2. PROTOTYPE - Clone and customize characters
        hero_proto = prototype_registry.get_character_prototype("hero_classic")
        if hero_proto:
            sidekick = hero_proto.clone_with_variations(
                name="Finn the Brave",
                additional_traits=["loyal"],
                role_override=None
            )
        
        # 3. DECORATOR - Enhance protagonist
        enhanced_hero = SimpleCharacter(
            protagonist.name,
            protagonist.describe(),
            base_power=60,
            base_abilities=protagonist.abilities
        )
        enhanced_hero = TitleDecorator(enhanced_hero, "champion")
        enhanced_hero = MagicPowerDecorator(enhanced_hero, "arcane", 15)
        enhanced_hero = EquipmentDecorator(
            enhanced_hero,
            item.name,
            "artifact",
            12,
            item.power
        )
        
        # 4. STATE - Create stateful characters
        stateful_hero = StatefulCharacter(protagonist.name, DeterminedState())
        stateful_villain = StatefulCharacter(antagonist.name, AngryState())
        
        # 5. OBSERVER - Set up character observers
        hero_observer = CharacterObserver(protagonist.name, {antagonist.name: "enemy", mentor.name: "friend"})
        villain_observer = CharacterObserver(antagonist.name, {protagonist.name: "enemy"})
        self.event_system.attach(hero_observer)
        self.event_system.attach(villain_observer)
        
        # 6. STRATEGY - Generate plot with Hero's Journey
        generator = StoryGenerator(HeroJourneyStrategy())
        plot_content = generator.generate(protagonist, antagonist, setting, conflict)
        
        # OBSERVER - Trigger events during story
        self.event_system.trigger(EventType.CONFLICT_START, protagonist.name, conflict_name=conflict.title)
        self.event_system.trigger(EventType.ITEM_FOUND, protagonist.name, item_name=item.name)
        self.event_system.trigger(EventType.BATTLE_START, protagonist.name, antagonist.name)
        self.event_system.trigger(EventType.BATTLE_END, protagonist.name, antagonist.name, allies=[protagonist.name, mentor.name])
        
        # 7. BUILDER - Construct the final story
        builder = EpicStoryBuilder()
        director = StoryDirector(builder)
        
        story = director.construct_full_story(
            title=title or f"The Legend of {protagonist.name}",
            genre=self.genre,
            protagonist=protagonist,
            antagonist=antagonist,
            mentor=mentor,
            setting=setting,
            conflict=conflict,
            item=item
        )
        
        # Add strategy-generated content and observer narration
        story.content.extend(plot_content)
        story.content.append("\n--- Observer Narration ---")
        story.content.append(self.narrator.get_full_narration())
        
        # Update metadata
        story.metadata.patterns_used = [
            "Abstract Factory", "Builder", "Prototype",
            "Composite", "Decorator", "Bridge",
            "Strategy", "State", "Observer"
        ]
        
        return story
    
    def generate_with_composite_structure(self, title: str = None) -> StoryStructure:
        """Generate story using Composite pattern structure."""
        elements = self.factory.create_all_elements()
        protagonist = elements['protagonist']
        antagonist = elements['antagonist']
        setting = elements['setting']
        conflict = elements['conflict']
        
        # Build composite structure
        story = StoryStructure(title or f"The Tale of {protagonist.name}")
        
        # ACT 1
        act1 = Act(1, "The Beginning")
        ch1 = Chapter(1, "The Ordinary World")
        scene1 = Scene("Introduction", setting.name)
        scene1.add(Description(setting.describe(), "setting"))
        scene1.add(Description(protagonist.describe(), "narrative"))
        scene1.add(Dialogue(protagonist.name, protagonist.motivation, "determined"))
        ch1.add(scene1)
        act1.add(ch1)
        story.add(act1)
        
        # ACT 2
        act2 = Act(2, "The Journey")
        ch2 = Chapter(2, "Rising Conflict")
        scene2 = Scene("The Confrontation", setting.features[0] if setting.features else setting.name)
        scene2.add(Event(conflict.describe(), "critical", [protagonist.name, antagonist.name]))
        scene2.add(Description(antagonist.describe(), "narrative"))
        scene2.add(Dialogue(antagonist.name, antagonist.motivation, "angry"))
        ch2.add(scene2)
        act2.add(ch2)
        story.add(act2)
        
        # ACT 3
        act3 = Act(3, "The Resolution")
        ch3 = Chapter(3, "Victory")
        scene3 = Scene("The Final Battle", setting.name)
        scene3.add(Event(f"{protagonist.name} defeats {antagonist.name}", "critical"))
        scene3.add(Description(conflict.resolution_hint, "narrative"))
        ch3.add(scene3)
        act3.add(ch3)
        story.add(act3)
        
        return story
    
    def render_story(self, story: Story, format_type: str = "text", detail_level: str = "detailed") -> str:
        """
        Render story using Bridge pattern.
        
        Args:
            story: Story to render
            format_type: "text", "html", or "json"
            detail_level: "detailed", "summary", or "outline"
        """
        # Select output format
        formats = {
            "text": TextOutput(),
            "html": HTMLOutput(),
            "json": JSONOutput()
        }
        output_format = formats.get(format_type, TextOutput())
        
        # Select renderer
        from ..structural.bridge import OutlineRenderer
        renderers = {
            "detailed": DetailedRenderer,
            "summary": SummaryRenderer,
            "outline": OutlineRenderer
        }
        renderer_class = renderers.get(detail_level, DetailedRenderer)
        renderer = renderer_class(output_format)
        
        return renderer.render(story)
    
    def demonstrate_all_patterns(self) -> str:
        """Generate demonstration of all patterns."""
        output = []
        output.append("=" * 60)
        output.append("PROCEDURAL STORY GENERATOR ENGINE")
        output.append("Design Pattern Demonstration")
        output.append("=" * 60)
        
        # 1. Abstract Factory
        output.append("\n1. ABSTRACT FACTORY PATTERN")
        output.append("-" * 40)
        for g in [Genre.FANTASY, Genre.SCIFI, Genre.HORROR]:
            factory = get_factory(g)
            hero = factory.create_protagonist()
            output.append(f"  {g.value}: {hero.name} - {hero.traits}")
        
        # 2. Builder
        output.append("\n2. BUILDER PATTERN")
        output.append("-" * 40)
        output.append("  EpicStoryBuilder: Creates detailed stories")
        output.append("  ShortStoryBuilder: Creates concise stories")
        
        # 3. Prototype
        output.append("\n3. PROTOTYPE PATTERN")
        output.append("-" * 40)
        protos = prototype_registry.list_prototypes()
        output.append(f"  Available prototypes: {len(protos)}")
        output.append(f"  Examples: {', '.join(protos[:5])}")
        
        # 4. Composite
        output.append("\n4. COMPOSITE PATTERN")
        output.append("-" * 40)
        output.append("  Story > Act > Chapter > Scene > Event/Dialogue")
        
        # 5. Decorator
        output.append("\n5. DECORATOR PATTERN")
        output.append("-" * 40)
        char = SimpleCharacter("Test Hero", base_power=50)
        char = MagicPowerDecorator(char, "arcane")
        char = TitleDecorator(char, "champion")
        output.append(f"  Enhanced: {char.get_name()}")
        output.append(f"  Power: {char.get_power_level()}")
        output.append(f"  Modifiers: {char.get_modifiers()}")
        
        # 6. Bridge
        output.append("\n6. BRIDGE PATTERN")
        output.append("-" * 40)
        output.append("  Renderers: Detailed, Summary, Outline")
        output.append("  Formats: Text, HTML, JSON")
        
        # 7. Strategy
        output.append("\n7. STRATEGY PATTERN")
        output.append("-" * 40)
        gen = StoryGenerator()
        strategies = gen.get_available_strategies()
        output.append(f"  Plot types: {', '.join(strategies.keys())}")
        
        # 8. State
        output.append("\n8. STATE PATTERN")
        output.append("-" * 40)
        hero = StatefulCharacter("Hero", DeterminedState())
        output.append(f"  Initial: {hero.get_current_description()}")
        hero.transition_to(FearfulState())
        output.append(f"  After fear: {hero.get_current_description()}")
        
        # 9. Observer
        output.append("\n9. OBSERVER PATTERN")
        output.append("-" * 40)
        output.append(f"  Observers attached: {self.event_system.get_observer_count()}")
        output.append(f"  Event types: {len(EventType)}")
        
        output.append("\n" + "=" * 60)
        output.append("All 9 patterns demonstrated successfully!")
        output.append("=" * 60)
        
        return "\n".join(output)


def create_engine(genre: str = "fantasy") -> ProceduralStoryEngine:
    """Factory function to create an engine."""
    genres = {
        "fantasy": Genre.FANTASY,
        "scifi": Genre.SCIFI,
        "horror": Genre.HORROR
    }
    return ProceduralStoryEngine(genres.get(genre.lower(), Genre.FANTASY))


__all__ = ['ProceduralStoryEngine', 'create_engine']
