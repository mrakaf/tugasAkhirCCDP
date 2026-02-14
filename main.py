"""
Procedural Story Generator - Main Demo Runner
==============================================
Demonstrates all 9 design patterns in action.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.core.models import Genre
from src.creational.abstract_factory import get_factory, FantasyFactory
from src.creational.builder import EpicStoryBuilder, ShortStoryBuilder, StoryDirector
from src.creational.prototype import prototype_registry, HeroArchetype, VillainArchetype
from src.structural.composite import StoryStructure, Act, Chapter, Scene, Event, Dialogue, Description
from src.structural.decorator import SimpleCharacter, MagicPowerDecorator, TitleDecorator
from src.structural.bridge import DetailedRenderer, SummaryRenderer, TextOutput, HTMLOutput
from src.behavioral.strategy import StoryGenerator, HeroJourneyStrategy, TragedyStrategy
from src.behavioral.state import StatefulCharacter, DeterminedState, AngryState, FearfulState, get_state
from src.behavioral.observer import StoryEvent, CharacterObserver, PlotTracker, NarratorObserver, EventType


def print_header(text: str):
    """Print a formatted header."""
    print("\n" + "=" * 70)
    print(f" {text}")
    print("=" * 70)


def print_subheader(text: str):
    """Print a formatted subheader."""
    print(f"\n{'-' * 50}")
    print(f" {text}")
    print(f"{'-' * 50}")


def demo_abstract_factory():
    """Demonstrate Abstract Factory pattern."""
    print_header("1. ABSTRACT FACTORY PATTERN")
    print("Creating themed story elements for different genres...\n")
    
    for genre in [Genre.FANTASY, Genre.SCIFI, Genre.HORROR]:
        factory = get_factory(genre)
        print(f"Genre: {genre.value.upper()}")
        print("-" * 30)
        
        protagonist = factory.create_protagonist()
        antagonist = factory.create_antagonist()
        setting = factory.create_setting()
        
        print(f"  Hero: {protagonist.name}")
        print(f"  Traits: {', '.join(protagonist.traits)}")
        print(f"  Villain: {antagonist.name}")
        print(f"  Setting: {setting.name}")
        print()


def demo_builder():
    """Demonstrate Builder pattern."""
    print_header("2. BUILDER PATTERN")
    print("Building stories step by step...\n")
    
    factory = FantasyFactory()
    elements = factory.create_all_elements()
    
    # Epic story
    print_subheader("Epic Story (detailed)")
    epic_builder = EpicStoryBuilder()
    director = StoryDirector(epic_builder)
    
    epic_story = director.construct_full_story(
        title="The Dragon's Crown",
        genre=Genre.FANTASY,
        protagonist=elements['protagonist'],
        antagonist=elements['antagonist'],
        mentor=elements['mentor'],
        setting=elements['setting'],
        conflict=elements['conflict'],
        item=elements['item']
    )
    
    print(f"  Title: {epic_story.metadata.title}")
    print(f"  Word Count: {epic_story.metadata.word_count}")
    print(f"  Characters: {len(epic_story.characters)}")
    
    # Short story
    print_subheader("Short Story (concise)")
    short_builder = ShortStoryBuilder()
    director.builder = short_builder
    
    short_story = director.construct_minimal_story(
        title="A Brief Tale",
        genre=Genre.FANTASY,
        protagonist=elements['protagonist'],
        setting=elements['setting']
    )
    
    print(f"  Title: {short_story.metadata.title}")
    print(f"  Word Count: {short_story.metadata.word_count}")


def demo_prototype():
    """Demonstrate Prototype pattern."""
    print_header("3. PROTOTYPE PATTERN")
    print("Cloning character archetypes with variations...\n")
    
    # List available prototypes
    prototypes = prototype_registry.list_prototypes()
    print(f"Available prototypes: {len(prototypes)}")
    print(f"  {', '.join(prototypes[:6])}...")
    print()
    
    # Clone hero with variations
    print_subheader("Cloning Hero Archetype")
    hero_proto = prototype_registry.get_character_prototype("hero_classic")
    if hero_proto:
        original = hero_proto.clone_with_variations(name="Original Hero")
        variant1 = hero_proto.clone_with_variations(
            name="Dark Hero",
            additional_traits=["mysterious", "brooding"]
        )
        variant2 = hero_proto.clone_with_variations(
            name="Young Hero",
            additional_abilities=["youthful energy"]
        )
        
        print(f"  Original: {original.name} - {original.traits}")
        print(f"  Variant 1: {variant1.name} - {variant1.traits}")
        print(f"  Variant 2: {variant2.name} - {variant2.abilities}")


def demo_composite():
    """Demonstrate Composite pattern."""
    print_header("4. COMPOSITE PATTERN")
    print("Building hierarchical story structure...\n")
    
    # Build story structure
    story = StoryStructure("The Nested Tale")
    
    act1 = Act(1, "Beginning")
    chapter1 = Chapter(1, "The Call")
    scene1 = Scene("Village Morning", "Peaceful Village")
    
    scene1.add(Description("The sun rose over the quiet village.", "setting"))
    scene1.add(Event("Hero wakes to a strange sound", "major", ["Hero"]))
    scene1.add(Dialogue("Hero", "What was that?", "curious"))
    
    chapter1.add(scene1)
    act1.add(chapter1)
    story.add(act1)
    
    # Print structure
    print("Story Structure:")
    print(f"  {story.title}")
    print(f"    └─ Act {act1.number}: {act1.title}")
    print(f"        └─ Chapter {chapter1.number}: {chapter1.title}")
    print(f"            └─ Scene: {scene1.title}")
    print(f"                └─ 3 elements (Description, Event, Dialogue)")
    
    # Statistics
    stats = story.get_statistics()
    print(f"\nStatistics: {stats}")


def demo_decorator():
    """Demonstrate Decorator pattern."""
    print_header("5. DECORATOR PATTERN")
    print("Enhancing characters with decorators...\n")
    
    # Create base character
    hero = SimpleCharacter("Aldric", "A simple farmer", base_power=40)
    print(f"Base Character:")
    print(f"  Name: {hero.get_name()}")
    print(f"  Power: {hero.get_power_level()}")
    print(f"  Modifiers: {hero.get_modifiers()}")
    
    # Add decorators
    print_subheader("Adding Enhancements")
    
    hero = TitleDecorator(hero, "knight")
    print(f"After title: {hero.get_name()}, Power: {hero.get_power_level()}")
    
    hero = MagicPowerDecorator(hero, "elemental", 12)
    print(f"After magic: Power: {hero.get_power_level()}, Abilities: {hero.get_abilities()[-1]}")
    
    print(f"\nFinal modifiers: {hero.get_modifiers()}")
    print(f"Action: {hero.perform_action()}")


def demo_bridge():
    """Demonstrate Bridge pattern."""
    print_header("6. BRIDGE PATTERN")
    print("Rendering stories in different formats...\n")
    
    # Create a simple story
    factory = FantasyFactory()
    builder = ShortStoryBuilder()
    director = StoryDirector(builder)
    
    elements = factory.create_all_elements()
    story = director.construct_minimal_story(
        "Bridge Demo",
        Genre.FANTASY,
        elements['protagonist'],
        elements['setting']
    )
    
    # Render in different formats
    print_subheader("Text Output (Summary)")
    text_renderer = SummaryRenderer(TextOutput())
    text_output = text_renderer.render(story)
    print(text_output[:500] + "..." if len(text_output) > 500 else text_output)
    
    print_subheader("HTML Output (Preview)")
    html_renderer = SummaryRenderer(HTMLOutput())
    html_output = html_renderer.render(story)
    print(f"Generated HTML: {len(html_output)} characters")
    print("Contains: <head>, <body>, <style>, semantic tags")


def demo_strategy():
    """Demonstrate Strategy pattern."""
    print_header("7. STRATEGY PATTERN")
    print("Generating plots with different strategies...\n")
    
    factory = FantasyFactory()
    elements = factory.create_all_elements()
    
    generator = StoryGenerator()
    strategies = generator.get_available_strategies()
    print(f"Available strategies: {list(strategies.keys())}")
    
    for name, strategy in list(strategies.items())[:2]:
        print_subheader(f"{strategy.get_name()} Plot")
        
        generator.strategy = strategy
        plot = generator.generate(
            elements['protagonist'],
            elements['antagonist'],
            elements['setting'],
            elements['conflict']
        )
        
        print(f"Themes: {strategy.get_themes()}")
        print(f"Plot points: {len(strategy.get_structure())}")
        # Print first few lines
        preview = "\n".join(plot[:5])
        print(f"Preview:\n{preview}")


def demo_state():
    """Demonstrate State pattern."""
    print_header("8. STATE PATTERN")
    print("Character behavior changes with emotional state...\n")
    
    hero = StatefulCharacter("Aldric", DeterminedState())
    
    print(f"Initial: {hero.get_current_description()}")
    print(f"Challenge reaction: {hero.react_to_challenge()}")
    print(f"Power modifier: {hero.get_power_modifier()}")
    
    print_subheader("Emotional Transitions")
    
    states = [FearfulState(), AngryState(), DeterminedState()]
    for state in states:
        hero.transition_to(state)
        print(f"\n{state.get_name().upper()}:")
        print(f"  {hero.get_current_description()}")
        print(f"  Threat reaction: {hero.react_to_threat()}")
    
    print(f"\nState history: {hero.state_history}")


def demo_observer():
    """Demonstrate Observer pattern."""
    print_header("9. OBSERVER PATTERN")
    print("Event-driven story progression...\n")
    
    # Create event system
    event_system = StoryEvent()
    
    # Create observers
    hero_observer = CharacterObserver("Aldric", {"Malachar": "enemy", "Gandrel": "friend"})
    villain_observer = CharacterObserver("Malachar", {"Aldric": "enemy"})
    plot_tracker = PlotTracker()
    narrator = NarratorObserver()
    
    # Attach observers
    event_system.attach(hero_observer)
    event_system.attach(villain_observer)
    event_system.attach(plot_tracker)
    event_system.attach(narrator)
    
    print(f"Observers attached: {event_system.get_observer_count()}")
    
    print_subheader("Triggering Events")
    
    events_to_trigger = [
        (EventType.CONFLICT_START, "Aldric", None, {"conflict_name": "The Dark Rising"}),
        (EventType.ITEM_FOUND, "Aldric", None, {"item_name": "The Sunblade"}),
        (EventType.BATTLE_START, "Aldric", "Malachar", {}),
        (EventType.CHARACTER_DEATH, "Malachar", "Gandrel", {}),
        (EventType.BATTLE_END, "Aldric", "Malachar", {"allies": ["Aldric", "Finn"]}),
    ]
    
    for event_type, source, target, details in events_to_trigger:
        print(f"\n> {event_type.value}: {source} -> {target or 'N/A'}")
        responses = event_system.trigger(event_type, source, target, **details)
        for response in responses:
            print(f"  {response}")
    
    print_subheader("Plot Status")
    print(f"Tension level: {plot_tracker.get_tension()}%")
    print(f"Current act: {plot_tracker.get_current_act()}")
    print(f"Milestones: {plot_tracker.get_milestones()}")


def demo_full_integration():
    """Demonstrate full integration of all patterns."""
    print_header("FULL INTEGRATION DEMO")
    print("Generating a complete story using all 9 patterns...\n")
    
    # Import engine
    from src.core.engine import ProceduralStoryEngine
    
    engine = ProceduralStoryEngine(Genre.FANTASY)
    
    # Show pattern demonstration
    print(engine.demonstrate_all_patterns())
    
    # Generate story
    print_subheader("Generating Complete Story")
    story = engine.generate_complete_story("The Hero's Destiny")
    
    print(f"Title: {story.metadata.title}")
    print(f"Genre: {story.metadata.genre.value}")
    print(f"Word Count: {story.metadata.word_count}")
    print(f"Characters: {len(story.characters)}")
    print(f"Patterns Used: {', '.join(story.metadata.patterns_used)}")
    
    # Render preview
    print_subheader("Story Preview")
    rendered = engine.render_story(story, "text", "summary")
    print(rendered[:800] + "..." if len(rendered) > 800 else rendered)


def main():
    """Run all demonstrations."""
    print("\n" + "=" * 70)
    print(" PROCEDURAL STORY GENERATOR ENGINE")
    print(" Design Pattern Analysis Project")
    print("=" * 70)
    print("\nThis demo showcases 9 design patterns:")
    print("  Creational: Abstract Factory, Builder, Prototype")
    print("  Structural: Composite, Decorator, Bridge")
    print("  Behavioral: Strategy, State, Observer")
    print("\n" + "=" * 70)
    
    # Run individual demos
    demo_abstract_factory()
    demo_builder()
    demo_prototype()
    demo_composite()
    demo_decorator()
    demo_bridge()
    demo_strategy()
    demo_state()
    demo_observer()
    
    # Full integration
    demo_full_integration()
    
    print("\n" + "=" * 70)
    print(" ALL DEMONSTRATIONS COMPLETE!")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
