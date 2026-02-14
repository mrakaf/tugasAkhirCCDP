# 🎭 Procedural Story Generator Engine

A Python-based engine demonstrating **9 Design Patterns** through a procedural narrative generation system.

## 📋 Project Overview

This project showcases the implementation and analysis of design patterns in the context of a **Procedural Story/Narrative Generator** - a system that can automatically generate stories with characters, plots, settings, and conflicts.

### Design Patterns Implemented

| Category | Pattern | Implementation |
|----------|---------|----------------|
| **Creational** | Abstract Factory | Theme-based factories (Fantasy, Sci-Fi, Horror) |
| | Builder | Story construction (Epic, Short) |
| | Prototype | Character/Plot archetype cloning |
| **Structural** | Composite | Story structure hierarchy |
| | Decorator | Character enhancement system |
| | Bridge | Rendering abstraction |
| **Behavioral** | Strategy | Plot generation algorithms |
| | State | Character emotional states |
| | Observer | Event-driven story progression |

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/Targaryen_TUBES_CCDP.git

# Navigate to project
cd Targaryen_TUBES_CCDP

# Install dependencies
pip install -r requirements.txt
```

### Running the Demo

```bash
python main.py
```

### Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific pattern tests
pytest tests/test_creational.py -v
pytest tests/test_structural.py -v
pytest tests/test_behavioral.py -v
```

## 📁 Project Structure

```
Targaryen_TUBES_CCDP/
├── src/
│   ├── core/
│   │   ├── models.py          # Core data models
│   │   └── engine.py          # Main integration engine
│   ├── creational/
│   │   ├── abstract_factory.py
│   │   ├── builder.py
│   │   └── prototype.py
│   ├── structural/
│   │   ├── composite.py
│   │   ├── decorator.py
│   │   └── bridge.py
│   └── behavioral/
│       ├── strategy.py
│       ├── state.py
│       └── observer.py
├── tests/
│   ├── test_creational.py
│   ├── test_structural.py
│   └── test_behavioral.py
├── main.py                    # Demo runner
├── requirements.txt
└── README.md
```

## 🎯 Design Pattern Details

### 1. Abstract Factory (Creational)
Creates families of related story elements without specifying concrete classes.
- `FantasyFactory` - Creates wizards, dragons, magical kingdoms
- `SciFiFactory` - Creates space explorers, AI, alien worlds
- `HorrorFactory` - Creates investigators, eldritch horrors

### 2. Builder (Creational)
Constructs complex stories step by step.
- `EpicStoryBuilder` - Detailed narratives with rich descriptions
- `ShortStoryBuilder` - Concise, compact narratives
- `StoryDirector` - Orchestrates the building process

### 3. Prototype (Creational)
Creates new characters by cloning existing archetypes.
- `HeroArchetype` - Classic, reluctant, anti-hero
- `VillainArchetype` - Tyrant, mastermind, tragic
- `PlotPrototype` - Quest, tragedy, rebirth plots

### 4. Composite (Structural)
Composes story elements into tree structures.
- Story → Act → Chapter → Scene → Event/Dialogue/Description

### 5. Decorator (Structural)
Dynamically adds powers and traits to characters.
- `MagicPowerDecorator` - Adds magical abilities
- `TitleDecorator` - Grants titles (Knight, Lord)
- `CurseDecorator` - Afflicts with curses

### 6. Bridge (Structural)
Separates rendering abstraction from output format.
- Renderers: Detailed, Summary, Outline
- Formats: Text, HTML, JSON

### 7. Strategy (Behavioral)
Defines different plot generation algorithms.
- `HeroJourneyStrategy` - Campbell's monomyth
- `TragedyStrategy` - Classical tragedy
- `ComedyStrategy` - Comedy with happy ending
- `MysteryStrategy` - Detective/mystery structure

### 8. State (Behavioral)
Changes character behavior based on emotional state.
- Happy, Sad, Angry, Fearful, Determined, Hopeful, Desperate

### 9. Observer (Behavioral)
Event-driven story progression with reactions.
- `CharacterObserver` - Characters react to events
- `PlotTracker` - Tracks plot milestones
- `NarratorObserver` - Generates narration

## 👥 Team

- **Team Name:** Targaryen
- **Members:** 2

## 📝 License

MIT License
