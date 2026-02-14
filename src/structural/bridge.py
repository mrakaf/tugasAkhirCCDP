"""
Bridge Pattern Implementation
=============================
Separates the story rendering abstraction from its implementation.

Pattern Components:
- Abstraction: StoryRenderer
- RefinedAbstraction: DetailedRenderer, SummaryRenderer
- Implementor: OutputFormat
- ConcreteImplementor: TextOutput, HTMLOutput, JSONOutput
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
import json
from datetime import datetime

from src.core.models import Story, Character, Setting, Conflict, Item


# ==================== IMPLEMENTOR ====================

class OutputFormat(ABC):
    """
    Implementor interface for output formatting.
    
    Defines the primitive operations that specific output
    formats must implement.
    """
    
    @abstractmethod
    def format_title(self, title: str) -> str:
        """Format a title."""
        pass
    
    @abstractmethod
    def format_header(self, text: str, level: int = 1) -> str:
        """Format a header at specified level."""
        pass
    
    @abstractmethod
    def format_paragraph(self, text: str) -> str:
        """Format a paragraph of text."""
        pass
    
    @abstractmethod
    def format_list(self, items: List[str]) -> str:
        """Format a list of items."""
        pass
    
    @abstractmethod
    def format_character(self, name: str, description: str, traits: List[str]) -> str:
        """Format a character description."""
        pass
    
    @abstractmethod
    def format_dialogue(self, speaker: str, text: str) -> str:
        """Format dialogue."""
        pass
    
    @abstractmethod
    def format_section_break(self) -> str:
        """Format a section break."""
        pass
    
    @abstractmethod
    def format_metadata(self, data: Dict[str, Any]) -> str:
        """Format metadata."""
        pass
    
    @abstractmethod
    def get_file_extension(self) -> str:
        """Get the appropriate file extension."""
        pass
    
    @abstractmethod
    def wrap_document(self, content: str, title: str) -> str:
        """Wrap content in document structure."""
        pass


class TextOutput(OutputFormat):
    """
    ConcreteImplementor - Plain text output format.
    """
    
    def __init__(self, line_width: int = 70):
        """
        Initialize text output.
        
        Args:
            line_width: Maximum line width for wrapping
        """
        self.line_width = line_width
    
    def format_title(self, title: str) -> str:
        """Format title with decorative borders."""
        border = "═" * self.line_width
        padding = (self.line_width - len(title)) // 2
        centered = " " * padding + title
        return f"{border}\n{centered}\n{border}\n"
    
    def format_header(self, text: str, level: int = 1) -> str:
        """Format header with underlines."""
        if level == 1:
            return f"\n{'=' * len(text)}\n{text}\n{'=' * len(text)}\n"
        elif level == 2:
            return f"\n{'-' * len(text)}\n{text}\n{'-' * len(text)}\n"
        else:
            return f"\n{text}\n{'-' * len(text)}\n"
    
    def format_paragraph(self, text: str) -> str:
        """Format paragraph with word wrapping."""
        words = text.split()
        lines = []
        current_line = []
        current_length = 0
        
        for word in words:
            if current_length + len(word) + 1 <= self.line_width:
                current_line.append(word)
                current_length += len(word) + 1
            else:
                lines.append(" ".join(current_line))
                current_line = [word]
                current_length = len(word)
        
        if current_line:
            lines.append(" ".join(current_line))
        
        return "\n".join(lines) + "\n"
    
    def format_list(self, items: List[str]) -> str:
        """Format as bullet list."""
        return "\n".join(f"  • {item}" for item in items) + "\n"
    
    def format_character(self, name: str, description: str, traits: List[str]) -> str:
        """Format character info."""
        traits_str = ", ".join(traits) if traits else "unknown"
        return f"[{name}]\n{description}\nTraits: {traits_str}\n"
    
    def format_dialogue(self, speaker: str, text: str) -> str:
        """Format dialogue."""
        return f'{speaker}: "{text}"\n'
    
    def format_section_break(self) -> str:
        """Create section break."""
        return "\n" + "─" * self.line_width + "\n"
    
    def format_metadata(self, data: Dict[str, Any]) -> str:
        """Format metadata."""
        lines = ["[Metadata]"]
        for key, value in data.items():
            lines.append(f"  {key}: {value}")
        return "\n".join(lines) + "\n"
    
    def get_file_extension(self) -> str:
        """Return .txt extension."""
        return ".txt"
    
    def wrap_document(self, content: str, title: str) -> str:
        """Wrap in simple text document."""
        header = self.format_title(title)
        footer = f"\n{'═' * self.line_width}\nGenerated by Procedural Story Generator\n{datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        return header + content + footer


class HTMLOutput(OutputFormat):
    """
    ConcreteImplementor - HTML output format.
    """
    
    def __init__(self, include_styles: bool = True):
        """
        Initialize HTML output.
        
        Args:
            include_styles: Whether to include inline CSS
        """
        self.include_styles = include_styles
    
    def _get_styles(self) -> str:
        """Get CSS styles."""
        return """
        <style>
            body { 
                font-family: 'Georgia', serif; 
                max-width: 800px; 
                margin: 0 auto; 
                padding: 20px;
                background: #f5f5dc;
                color: #333;
            }
            .title { 
                text-align: center; 
                border: 3px double #8b4513;
                padding: 20px;
                margin-bottom: 30px;
                background: #fff8dc;
            }
            .title h1 { margin: 0; color: #8b4513; }
            h2 { color: #8b4513; border-bottom: 2px solid #daa520; }
            h3 { color: #a0522d; }
            .character { 
                background: #fff; 
                border-left: 4px solid #8b4513;
                padding: 10px;
                margin: 10px 0;
            }
            .dialogue { 
                font-style: italic;
                margin-left: 20px;
                color: #555;
            }
            .dialogue .speaker { 
                font-weight: bold;
                font-style: normal;
                color: #8b4513;
            }
            .section-break { 
                text-align: center;
                margin: 30px 0;
                color: #daa520;
            }
            .metadata { 
                font-size: 0.9em;
                color: #666;
                border-top: 1px solid #ddd;
                padding-top: 10px;
                margin-top: 30px;
            }
            ul { list-style-type: none; padding-left: 20px; }
            ul li::before { content: "✦ "; color: #daa520; }
        </style>
        """
    
    def format_title(self, title: str) -> str:
        """Format title in HTML."""
        return f'<div class="title"><h1>{title}</h1></div>\n'
    
    def format_header(self, text: str, level: int = 1) -> str:
        """Format header tag."""
        tag = f"h{min(level + 1, 6)}"
        return f"<{tag}>{text}</{tag}>\n"
    
    def format_paragraph(self, text: str) -> str:
        """Format paragraph tag."""
        return f"<p>{text}</p>\n"
    
    def format_list(self, items: List[str]) -> str:
        """Format as HTML list."""
        list_items = "\n".join(f"    <li>{item}</li>" for item in items)
        return f"<ul>\n{list_items}\n</ul>\n"
    
    def format_character(self, name: str, description: str, traits: List[str]) -> str:
        """Format character in HTML."""
        traits_str = ", ".join(traits) if traits else "unknown"
        return f"""<div class="character">
    <h4>{name}</h4>
    <p>{description}</p>
    <p><em>Traits: {traits_str}</em></p>
</div>\n"""
    
    def format_dialogue(self, speaker: str, text: str) -> str:
        """Format dialogue in HTML."""
        return f'<p class="dialogue"><span class="speaker">{speaker}:</span> "{text}"</p>\n'
    
    def format_section_break(self) -> str:
        """Create section break."""
        return '<div class="section-break">✦ ✦ ✦</div>\n'
    
    def format_metadata(self, data: Dict[str, Any]) -> str:
        """Format metadata."""
        items = "\n".join(f"<li><strong>{k}:</strong> {v}</li>" for k, v in data.items())
        return f'<div class="metadata"><ul>{items}</ul></div>\n'
    
    def get_file_extension(self) -> str:
        """Return .html extension."""
        return ".html"
    
    def wrap_document(self, content: str, title: str) -> str:
        """Wrap in HTML document."""
        styles = self._get_styles() if self.include_styles else ""
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    {styles}
</head>
<body>
{content}
</body>
</html>"""


class JSONOutput(OutputFormat):
    """
    ConcreteImplementor - JSON output format.
    
    Structures content as JSON for data processing.
    """
    
    def __init__(self, pretty: bool = True):
        """
        Initialize JSON output.
        
        Args:
            pretty: Whether to pretty-print JSON
        """
        self.pretty = pretty
        self._sections: List[Dict[str, Any]] = []
    
    def format_title(self, title: str) -> str:
        """Store title as JSON."""
        return json.dumps({"type": "title", "content": title})
    
    def format_header(self, text: str, level: int = 1) -> str:
        """Store header as JSON."""
        return json.dumps({"type": "header", "level": level, "content": text})
    
    def format_paragraph(self, text: str) -> str:
        """Store paragraph as JSON."""
        return json.dumps({"type": "paragraph", "content": text})
    
    def format_list(self, items: List[str]) -> str:
        """Store list as JSON."""
        return json.dumps({"type": "list", "items": items})
    
    def format_character(self, name: str, description: str, traits: List[str]) -> str:
        """Store character as JSON."""
        return json.dumps({
            "type": "character",
            "name": name,
            "description": description,
            "traits": traits
        })
    
    def format_dialogue(self, speaker: str, text: str) -> str:
        """Store dialogue as JSON."""
        return json.dumps({"type": "dialogue", "speaker": speaker, "text": text})
    
    def format_section_break(self) -> str:
        """Store section break as JSON."""
        return json.dumps({"type": "section_break"})
    
    def format_metadata(self, data: Dict[str, Any]) -> str:
        """Store metadata as JSON."""
        return json.dumps({"type": "metadata", "data": data})
    
    def get_file_extension(self) -> str:
        """Return .json extension."""
        return ".json"
    
    def wrap_document(self, content: str, title: str) -> str:
        """Parse and wrap in JSON document structure."""
        # Parse the JSON strings back into objects
        sections = []
        for line in content.strip().split("\n"):
            if line.strip():
                try:
                    sections.append(json.loads(line))
                except json.JSONDecodeError:
                    sections.append({"type": "raw", "content": line})
        
        document = {
            "document": {
                "title": title,
                "generated_at": datetime.now().isoformat(),
                "generator": "Procedural Story Generator",
                "sections": sections
            }
        }
        
        if self.pretty:
            return json.dumps(document, indent=2, ensure_ascii=False)
        return json.dumps(document, ensure_ascii=False)


# ==================== ABSTRACTION ====================

class StoryRenderer(ABC):
    """
    Abstraction - Defines the high-level interface for rendering stories.
    
    Uses an OutputFormat implementor to produce output.
    """
    
    def __init__(self, output_format: OutputFormat):
        """
        Initialize renderer with an output format.
        
        Args:
            output_format: The output format implementor
        """
        self._format = output_format
    
    @property
    def format(self) -> OutputFormat:
        """Get the current output format."""
        return self._format
    
    @format.setter
    def format(self, output_format: OutputFormat) -> None:
        """Change the output format."""
        self._format = output_format
    
    @abstractmethod
    def render(self, story: Story) -> str:
        """
        Render a story using the current output format.
        
        Args:
            story: The story to render
            
        Returns:
            Formatted string representation
        """
        pass
    
    def save_to_file(self, story: Story, filename: str) -> str:
        """
        Render and save story to file.
        
        Args:
            story: The story to render
            filename: Base filename (extension added automatically)
            
        Returns:
            Full path of saved file
        """
        content = self.render(story)
        full_path = filename + self._format.get_file_extension()
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return full_path


class DetailedRenderer(StoryRenderer):
    """
    RefinedAbstraction - Renders stories with full detail.
    
    Includes all characters, settings, conflicts, and full narrative.
    """
    
    def render(self, story: Story) -> str:
        """Render story with complete details."""
        parts = []
        
        # Title
        parts.append(self._format.format_title(story.metadata.title))
        
        # Metadata
        metadata = {
            "Genre": story.metadata.genre.value,
            "Word Count": story.metadata.word_count,
            "Patterns Used": ", ".join(story.metadata.patterns_used) or "N/A"
        }
        parts.append(self._format.format_metadata(metadata))
        
        # Characters section
        parts.append(self._format.format_header("DRAMATIS PERSONAE", 1))
        for char in story.characters:
            parts.append(self._format.format_character(
                char.name,
                char.describe(),
                char.traits
            ))
        
        parts.append(self._format.format_section_break())
        
        # Setting
        if story.settings:
            parts.append(self._format.format_header("SETTING", 1))
            for setting in story.settings:
                parts.append(self._format.format_paragraph(setting.describe()))
                if setting.features:
                    parts.append(self._format.format_list(setting.features))
        
        parts.append(self._format.format_section_break())
        
        # Conflict
        if story.conflict:
            parts.append(self._format.format_header("THE CONFLICT", 1))
            parts.append(self._format.format_paragraph(story.conflict.describe()))
        
        parts.append(self._format.format_section_break())
        
        # Items
        if story.items:
            parts.append(self._format.format_header("KEY ARTIFACTS", 1))
            for item in story.items:
                parts.append(self._format.format_paragraph(item.describe()))
        
        parts.append(self._format.format_section_break())
        
        # Main content
        parts.append(self._format.format_header("THE STORY", 1))
        for content in story.content:
            if isinstance(content, str):
                parts.append(self._format.format_paragraph(content))
            else:
                parts.append(self._format.format_paragraph(str(content)))
        
        # Wrap in document
        content = "\n".join(parts)
        return self._format.wrap_document(content, story.metadata.title)


class SummaryRenderer(StoryRenderer):
    """
    RefinedAbstraction - Renders a condensed story summary.
    
    Includes only key information for quick overview.
    """
    
    def render(self, story: Story) -> str:
        """Render story as condensed summary."""
        parts = []
        
        # Title
        parts.append(self._format.format_title(story.metadata.title + " (Summary)"))
        
        # Quick metadata
        parts.append(self._format.format_paragraph(
            f"Genre: {story.metadata.genre.value} | "
            f"Words: {story.metadata.word_count}"
        ))
        
        # Main characters only
        parts.append(self._format.format_header("Main Characters", 2))
        protagonist = story.get_protagonist()
        antagonist = story.get_antagonist()
        
        if protagonist:
            parts.append(self._format.format_paragraph(
                f"Hero: {protagonist.name} - {protagonist.motivation}"
            ))
        if antagonist:
            parts.append(self._format.format_paragraph(
                f"Villain: {antagonist.name} - {antagonist.motivation}"
            ))
        
        # Conflict summary
        if story.conflict:
            parts.append(self._format.format_header("Central Conflict", 2))
            parts.append(self._format.format_paragraph(story.conflict.title))
            parts.append(self._format.format_paragraph(story.conflict.stakes))
        
        # Setting summary
        if story.settings:
            parts.append(self._format.format_header("Setting", 2))
            parts.append(self._format.format_paragraph(story.settings[0].name))
        
        # Wrap in document
        content = "\n".join(parts)
        return self._format.wrap_document(content, story.metadata.title)


class OutlineRenderer(StoryRenderer):
    """
    RefinedAbstraction - Renders story as an outline.
    
    Shows story structure without full prose.
    """
    
    def render(self, story: Story) -> str:
        """Render story structure as outline."""
        parts = []
        
        # Title
        parts.append(self._format.format_title(story.metadata.title + " (Outline)"))
        
        # Characters outline
        parts.append(self._format.format_header("Characters", 1))
        char_names = [f"{c.name} ({c.role.value})" for c in story.characters]
        parts.append(self._format.format_list(char_names))
        
        # Items outline
        if story.items:
            parts.append(self._format.format_header("Key Items", 1))
            item_names = [item.name for item in story.items]
            parts.append(self._format.format_list(item_names))
        
        # Story structure outline
        parts.append(self._format.format_header("Story Structure", 1))
        structure_points = [
            "Act I: Introduction and Setup",
            "Act II: Rising Action and Conflict",
            "Act III: Climax and Resolution"
        ]
        parts.append(self._format.format_list(structure_points))
        
        # Wrap in document
        content = "\n".join(parts)
        return self._format.wrap_document(content, story.metadata.title)


# Convenience exports
__all__ = [
    'OutputFormat',
    'TextOutput',
    'HTMLOutput',
    'JSONOutput',
    'StoryRenderer',
    'DetailedRenderer',
    'SummaryRenderer',
    'OutlineRenderer'
]
