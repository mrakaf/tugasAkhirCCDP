"""
Strategy Pattern Implementation
===============================
Defines a family of plot generation algorithms.

Pattern Components:
- Strategy: PlotStrategy (interface)
- ConcreteStrategy: HeroJourneyStrategy, TragedyStrategy, ComedyStrategy, MysteryStrategy
- Context: StoryGenerator (uses strategies)
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
import random

from src.core.models import Story, Character, Setting, Conflict


@dataclass
class PlotPoint:
    """
    Represents a point in the plot structure.
    """
    name: str
    description: str
    position: float  # 0.0 to 1.0 (beginning to end)
    importance: str = "normal"  # minor, normal, major, critical


class PlotStrategy(ABC):
    """
    Strategy interface for plot generation.
    
    Each concrete strategy implements a different plot structure
    (Hero's Journey, Tragedy, Comedy, Mystery, etc.)
    """
    
    @abstractmethod
    def get_name(self) -> str:
        """Get the strategy name."""
        pass
    
    @abstractmethod
    def get_structure(self) -> List[PlotPoint]:
        """
        Get the plot structure as a list of plot points.
        
        Returns:
            List of PlotPoint objects defining the story structure
        """
        pass
    
    @abstractmethod
    def generate_plot(
        self,
        protagonist: Character,
        antagonist: Optional[Character],
        setting: Setting,
        conflict: Conflict
    ) -> List[str]:
        """
        Generate plot content based on the strategy.
        
        Args:
            protagonist: Main character
            antagonist: Villain (if any)
            setting: Story setting
            conflict: Main conflict
            
        Returns:
            List of narrative strings representing the plot
        """
        pass
    
    def get_themes(self) -> List[str]:
        """Get themes associated with this plot type."""
        return ["transformation", "conflict", "resolution"]


class HeroJourneyStrategy(PlotStrategy):
    """
    ConcreteStrategy - The Hero's Journey (Monomyth).
    
    Follows Joseph Campbell's monomyth structure with
    departure, initiation, and return phases.
    """
    
    def get_name(self) -> str:
        return "Hero's Journey"
    
    def get_structure(self) -> List[PlotPoint]:
        return [
            PlotPoint("The Ordinary World", "Hero in their normal environment", 0.0),
            PlotPoint("Call to Adventure", "Hero receives the call", 0.1, "major"),
            PlotPoint("Refusal of the Call", "Hero hesitates", 0.15),
            PlotPoint("Meeting the Mentor", "Hero meets a guide", 0.2, "major"),
            PlotPoint("Crossing the Threshold", "Hero enters the special world", 0.25, "critical"),
            PlotPoint("Tests, Allies, Enemies", "Hero faces challenges", 0.4),
            PlotPoint("Approach to the Inmost Cave", "Preparation for ordeal", 0.5),
            PlotPoint("The Ordeal", "Hero faces greatest fear", 0.6, "critical"),
            PlotPoint("Reward", "Hero gains the prize", 0.7, "major"),
            PlotPoint("The Road Back", "Hero returns", 0.8),
            PlotPoint("Resurrection", "Final test", 0.9, "critical"),
            PlotPoint("Return with the Elixir", "Hero brings boon home", 1.0, "major")
        ]
    
    def get_themes(self) -> List[str]:
        return ["growth", "courage", "transformation", "sacrifice", "redemption"]
    
    def generate_plot(
        self,
        protagonist: Character,
        antagonist: Optional[Character],
        setting: Setting,
        conflict: Conflict
    ) -> List[str]:
        """Generate Hero's Journey plot."""
        plot = []
        hero = protagonist.name
        villain = antagonist.name if antagonist else "the darkness"
        
        # ACT I - Departure
        plot.append(f"\n{'='*60}\nACT I: THE DEPARTURE\n{'='*60}\n")
        
        plot.append(f"THE ORDINARY WORLD\n{'-'*40}")
        plot.append(f"In {setting.name}, {hero} lived a quiet life. {protagonist.backstory}")
        plot.append(f"Little did they know that fate had extraordinary plans.\n")
        
        plot.append(f"THE CALL TO ADVENTURE\n{'-'*40}")
        plot.append(f"The day everything changed came without warning.")
        plot.append(f"{conflict.title} - {conflict.description}")
        plot.append(f"{hero} felt the weight of destiny pressing down upon them.\n")
        
        plot.append(f"CROSSING THE THRESHOLD\n{'-'*40}")
        plot.append(f'"{protagonist.motivation}" {hero} declared, stepping into the unknown.')
        plot.append(f"The journey had truly begun.\n")
        
        # ACT II - Initiation
        plot.append(f"\n{'='*60}\nACT II: THE INITIATION\n{'='*60}\n")
        
        plot.append(f"TESTS AND TRIALS\n{'-'*40}")
        if protagonist.abilities:
            plot.append(f"Through countless challenges, {hero} honed their abilities:")
            plot.append(f"  - {', '.join(protagonist.abilities)}")
        plot.append(f"Each trial brought them closer to their destiny.\n")
        
        plot.append(f"THE ORDEAL\n{'-'*40}")
        plot.append(f"At the darkest hour, {hero} faced their greatest fear.")
        if antagonist:
            plot.append(f"{villain} stood before them, embodying everything they fought against.")
            plot.append(f'"{antagonist.motivation}" {villain} declared with menace.')
        plot.append(f"Death seemed certain, but {hero}'s spirit would not break.\n")
        
        plot.append(f"THE REWARD\n{'-'*40}")
        plot.append(f"Through determination and sacrifice, {hero} emerged victorious.")
        plot.append(f"They had gained not just victory, but wisdom beyond measure.\n")
        
        # ACT III - Return
        plot.append(f"\n{'='*60}\nACT III: THE RETURN\n{'='*60}\n")
        
        plot.append(f"THE RESURRECTION\n{'-'*40}")
        plot.append(f"One final test remained. {conflict.resolution_hint}")
        plot.append(f"{hero} drew upon everything they had learned, everything they had become.\n")
        
        plot.append(f"RETURN WITH THE ELIXIR\n{'-'*40}")
        plot.append(f"{setting.name} could now heal. {hero} had fulfilled their destiny.")
        plot.append(f"They returned not as the person who left, but as a legend.")
        plot.append(f"The hero's journey was complete, but their story would echo through the ages.\n")
        
        return plot


class TragedyStrategy(PlotStrategy):
    """
    ConcreteStrategy - Classical Tragedy structure.
    
    Follows the Aristotelian tragedy with hamartia (fatal flaw),
    peripeteia (reversal), and catharsis.
    """
    
    def get_name(self) -> str:
        return "Tragedy"
    
    def get_structure(self) -> List[PlotPoint]:
        return [
            PlotPoint("Exposition", "Introduction at height of fortune", 0.0),
            PlotPoint("Rising Action", "Success breeds hubris", 0.2),
            PlotPoint("Hamartia Revealed", "The fatal flaw appears", 0.35, "major"),
            PlotPoint("First Reversal", "Fortune begins to turn", 0.45, "major"),
            PlotPoint("Recognition", "Hero realizes their mistake", 0.55, "critical"),
            PlotPoint("Falling Action", "Consequences mount", 0.7),
            PlotPoint("Catastrophe", "Inevitable downfall", 0.85, "critical"),
            PlotPoint("Catharsis", "Audience purging of emotions", 1.0)
        ]
    
    def get_themes(self) -> List[str]:
        return ["hubris", "fate", "downfall", "recognition", "catharsis"]
    
    def generate_plot(
        self,
        protagonist: Character,
        antagonist: Optional[Character],
        setting: Setting,
        conflict: Conflict
    ) -> List[str]:
        """Generate tragic plot."""
        plot = []
        hero = protagonist.name
        
        # Tragic Flaw Assignment
        tragic_flaws = ["pride", "ambition", "jealousy", "vengeance", "love"]
        flaw = random.choice(tragic_flaws)
        
        # Exposition - Height of Fortune
        plot.append(f"\n{'='*60}\nPROLOGUE: AT THE HEIGHT\n{'='*60}\n")
        plot.append(f"In {setting.name}, none stood higher than {hero}.")
        plot.append(f"Blessed with {', '.join(protagonist.traits[:2])}, they seemed destined for greatness.")
        plot.append(f"But the gods do not suffer such pride lightly.\n")
        
        # Rising Action - Hubris
        plot.append(f"\n{'='*60}\nACT I: THE FATAL FLAW\n{'='*60}\n")
        plot.append(f"Success after success. Victory after victory.")
        plot.append(f"Yet within {hero}'s heart grew the seed of destruction: {flaw}.")
        plot.append(f'"{protagonist.motivation}" they declared, blind to the precipice before them.\n')
        
        # The Conflict Arrives
        plot.append(f"\n{'='*60}\nACT II: THE REVERSAL\n{'='*60}\n")
        plot.append(f"{conflict.title}")
        plot.append(f"{conflict.description}")
        plot.append(f"Where once stood triumph, now shadows gathered.")
        
        if antagonist:
            plot.append(f"\n{antagonist.name} appeared, the instrument of fate.")
            plot.append(f'"{antagonist.motivation}" they proclaimed, sealing {hero}\'s doom.\n')
        
        # Recognition - Anagnorisis
        plot.append(f"\n{'='*60}\nACT III: THE RECOGNITION\n{'='*60}\n")
        plot.append(f"Too late did {hero} see the truth.")
        plot.append(f"Their {flaw} had been their undoing all along.")
        plot.append(f'"I see now," {hero} whispered, "what I could not see before."')
        plot.append(f"But recognition without the power to change is the cruelest fate of all.\n")
        
        # Catastrophe
        plot.append(f"\n{'='*60}\nACT IV: THE FALL\n{'='*60}\n")
        plot.append(f"And so the great {hero} fell.")
        plot.append(f"Not by enemy's hand, but by the weight of their own flaws.")
        plot.append(f"In {setting.name}, they speak still of what was lost.")
        plot.append(f"A cautionary tale whispered through generations.\n")
        
        # Catharsis
        plot.append(f"{'='*60}")
        plot.append(f"Let those who witness this tragedy take heed:")
        plot.append(f"That which raises us highest is often what brings us lowest.")
        plot.append(f"{'='*60}\n")
        
        return plot


class ComedyStrategy(PlotStrategy):
    """
    ConcreteStrategy - Comedy structure.
    
    Follows the classical comedy pattern with confusion,
    complications, and joyful resolution.
    """
    
    def get_name(self) -> str:
        return "Comedy"
    
    def get_structure(self) -> List[PlotPoint]:
        return [
            PlotPoint("Setup", "Normal world with hidden tensions", 0.0),
            PlotPoint("Complication", "Misunderstanding arises", 0.15, "major"),
            PlotPoint("Rising Chaos", "Complications multiply", 0.3),
            PlotPoint("Peak Confusion", "Maximum chaos and misunderstanding", 0.5, "critical"),
            PlotPoint("Recognition", "Truth begins to emerge", 0.7, "major"),
            PlotPoint("Resolution", "All is revealed", 0.85, "critical"),
            PlotPoint("Celebration", "Happy ending", 1.0)
        ]
    
    def get_themes(self) -> List[str]:
        return ["love", "mistaken identity", "reconciliation", "joy", "forgiveness"]
    
    def generate_plot(
        self,
        protagonist: Character,
        antagonist: Optional[Character],
        setting: Setting,
        conflict: Conflict
    ) -> List[str]:
        """Generate comedic plot."""
        plot = []
        hero = protagonist.name
        
        # Setup with humor
        plot.append(f"\n{'='*60}\nACT I: THE SETUP\n{'='*60}\n")
        plot.append(f"In the peculiar realm of {setting.name}, nothing was ever quite as it seemed.")
        plot.append(f"{hero}, being {' and '.join(protagonist.traits[:2])}, had a talent for finding trouble.")
        plot.append(f"Or rather, trouble had a talent for finding them.\n")
        
        # The Complication
        plot.append(f"\n{'='*60}\nACT II: THE MISUNDERSTANDING\n{'='*60}\n")
        plot.append(f"It all started with a simple misunderstanding.")
        plot.append(f"{conflict.title} - or so they thought.")
        plot.append(f"\"This is absolutely not what it looks like,\" {hero} explained to no one in particular.")
        plot.append(f"Narrator: It was exactly what it looked like.\n")
        
        if antagonist:
            plot.append(f"{antagonist.name} entered the scene, making everything worse.")
            plot.append(f'"I shall—" they began, but tripped over a conveniently placed obstacle.')
            plot.append(f'"As I was saying," they continued with as much dignity as possible.\n')
        
        # Peak Chaos
        plot.append(f"\n{'='*60}\nACT III: MAXIMUM CHAOS\n{'='*60}\n")
        plot.append(f"Somehow, the situation managed to become even MORE complicated.")
        plot.append(f"There were at least three misunderstandings happening simultaneously.")
        plot.append(f"Someone was hiding behind something. Someone else was wearing a disguise.")
        plot.append(f"{hero} briefly wondered if life was always this absurd.")
        plot.append(f"(It was. It definitely was.)\n")
        
        # Resolution
        plot.append(f"\n{'='*60}\nACT IV: THE REVELATION\n{'='*60}\n")
        plot.append(f"\"Wait,\" said everyone simultaneously. \"You mean—\"")
        plot.append(f"\"Yes,\" replied everyone else.")
        plot.append(f"The great misunderstanding was finally unraveled.")
        plot.append(f"It turned out that {conflict.resolution_hint}")
        plot.append(f"Everyone felt rather silly about the whole affair.\n")
        
        # Happy Ending
        plot.append(f"\n{'='*60}\nEPILOGUE: ALL'S WELL THAT ENDS WELL\n{'='*60}\n")
        plot.append(f"And so, in {setting.name}, harmony was restored.")
        plot.append(f"{hero} learned a valuable lesson about communication.")
        if antagonist:
            plot.append(f"Even {antagonist.name} joined in the celebration (somewhat reluctantly).")
        plot.append(f"There was feasting, laughter, and surprisingly good cheese.")
        plot.append(f"THE END (happily ever after)\n")
        
        return plot


class MysteryStrategy(PlotStrategy):
    """
    ConcreteStrategy - Mystery/Detective story structure.
    
    Follows the classic mystery pattern with clues,
    red herrings, and revelation.
    """
    
    def get_name(self) -> str:
        return "Mystery"
    
    def get_structure(self) -> List[PlotPoint]:
        return [
            PlotPoint("The Hook", "Mystery is presented", 0.0, "critical"),
            PlotPoint("Investigation Begins", "Detective takes the case", 0.1),
            PlotPoint("First Clue", "Initial evidence found", 0.2, "major"),
            PlotPoint("Red Herring", "False lead explored", 0.35),
            PlotPoint("Second Clue", "Pattern emerges", 0.45, "major"),
            PlotPoint("Complication", "Danger or setback", 0.6, "major"),
            PlotPoint("Key Insight", "Pieces fall into place", 0.75, "critical"),
            PlotPoint("Confrontation", "Truth revealed", 0.85, "critical"),
            PlotPoint("Resolution", "Justice served", 1.0)
        ]
    
    def get_themes(self) -> List[str]:
        return ["truth", "justice", "deception", "observation", "revelation"]
    
    def generate_plot(
        self,
        protagonist: Character,
        antagonist: Optional[Character],
        setting: Setting,
        conflict: Conflict
    ) -> List[str]:
        """Generate mystery plot."""
        plot = []
        detective = protagonist.name
        
        # The Hook
        plot.append(f"\n{'='*60}\nPART I: THE MYSTERY\n{'='*60}\n")
        plot.append(f"CASE FILE: {conflict.title}")
        plot.append(f"LOCATION: {setting.name}")
        plot.append(f"STATUS: UNSOLVED\n")
        plot.append(f"{conflict.description}")
        plot.append(f"Stakes: {conflict.stakes}\n")
        plot.append(f"{detective}, known for being {' and '.join(protagonist.traits[:2])}, took the case.")
        plot.append(f'"{protagonist.motivation}" they murmured, examining the scene.\n')
        
        # Investigation
        plot.append(f"\n{'='*60}\nPART II: THE INVESTIGATION\n{'='*60}\n")
        plot.append(f"CLUE #1: Something didn't add up. The evidence pointed in too many directions.")
        plot.append(f"{detective} made notes, their {protagonist.abilities[0] if protagonist.abilities else 'keen mind'} already working.")
        plot.append(f"\nRED HERRING: The obvious suspect seemed too obvious.")
        plot.append(f'"No," {detective} shook their head. "Too easy. Too convenient."\n')
        plot.append(f"CLUE #2: A pattern emerged from the chaos.")
        plot.append(f"Connections that no one else had seen began to form.\n")
        
        # Complication
        if antagonist:
            plot.append(f"\n{'='*60}\nPART III: THE DANGER\n{'='*60}\n")
            plot.append(f"But {detective} was getting too close to the truth.")
            plot.append(f"The perpetrator—{antagonist.name}—knew they were being hunted.")
            plot.append(f'"{antagonist.motivation}" {antagonist.name} thought in the shadows.')
            plot.append(f"A confrontation was inevitable.\n")
        
        # Revelation
        plot.append(f"\n{'='*60}\nPART IV: THE REVELATION\n{'='*60}\n")
        plot.append(f'"I know what happened," {detective} announced.')
        plot.append(f'"I know WHO did it."')
        plot.append(f'"And more importantly... I know WHY."\n')
        
        if antagonist:
            plot.append(f"All eyes turned to {antagonist.name}.")
            plot.append(f'"How did you—" they began.')
            plot.append(f'"{conflict.resolution_hint}" {detective} explained methodically.\n')
        
        # Resolution
        plot.append(f"\n{'='*60}\nEPILOGUE: JUSTICE\n{'='*60}\n")
        plot.append(f"CASE STATUS: SOLVED")
        plot.append(f"The mystery of {setting.name} was laid to rest.")
        plot.append(f"{detective} closed the case file, already thinking of the next puzzle.")
        plot.append(f"For in a world full of mysteries, there was always another truth to uncover.\n")
        
        return plot


class StoryGenerator:
    """
    Context class that uses a PlotStrategy.
    
    Allows runtime switching of plot generation algorithms.
    """
    
    def __init__(self, strategy: Optional[PlotStrategy] = None):
        """
        Initialize with an optional strategy.
        
        Args:
            strategy: The plot strategy to use (defaults to HeroJourneyStrategy)
        """
        self._strategy = strategy or HeroJourneyStrategy()
    
    @property
    def strategy(self) -> PlotStrategy:
        """Get current strategy."""
        return self._strategy
    
    @strategy.setter
    def strategy(self, strategy: PlotStrategy) -> None:
        """Set the plot strategy."""
        self._strategy = strategy
    
    def generate(
        self,
        protagonist: Character,
        antagonist: Optional[Character],
        setting: Setting,
        conflict: Conflict
    ) -> List[str]:
        """
        Generate plot using the current strategy.
        
        Args:
            protagonist: Main character
            antagonist: Villain (optional)
            setting: Story setting
            conflict: Main conflict
            
        Returns:
            List of narrative strings
        """
        plot_content = self._strategy.generate_plot(
            protagonist, antagonist, setting, conflict
        )
        
        # Add strategy metadata
        header = [
            f"PLOT TYPE: {self._strategy.get_name()}",
            f"THEMES: {', '.join(self._strategy.get_themes())}",
            ""
        ]
        
        return header + plot_content
    
    def get_available_strategies(self) -> Dict[str, PlotStrategy]:
        """Get all available strategies."""
        return {
            "hero_journey": HeroJourneyStrategy(),
            "tragedy": TragedyStrategy(),
            "comedy": ComedyStrategy(),
            "mystery": MysteryStrategy()
        }


# Convenience exports
__all__ = [
    'PlotPoint',
    'PlotStrategy',
    'HeroJourneyStrategy',
    'TragedyStrategy',
    'ComedyStrategy',
    'MysteryStrategy',
    'StoryGenerator'
]
