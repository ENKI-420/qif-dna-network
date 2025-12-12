#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║           ASCII RAIN THEATRICAL TERMINAL ENGINE v1.0                         ║
║           dna::}{::lang Studio-Quality Terminal Documentaries                ║
║                                                                              ║
║   A cinematic terminal experience featuring:                                 ║
║   - Matrix-style rain effects with DNA symbols                               ║
║   - Theatrical scene transitions                                             ║
║   - CRSM-aware visual effects                                                ║
║   - Interactive demonstrations                                               ║
║   - DARPA-grade presentation quality                                         ║
║                                                                              ║
║   Author: Devin Phillip Davis / Agile Defense Systems, LLC (CAGE: 9HUP5)     ║
║   Classification: UNCLASSIFIED // FOUO                                       ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import time
import random
import threading
import asyncio
from datetime import datetime
from typing import List, Dict, Optional, Callable, Tuple
from dataclasses import dataclass, field
from enum import Enum
import math

# ═══════════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════════

LAMBDA_PHI = 2.176435e-8
THETA_LOCK = 51.843
PHI_THRESHOLD = 0.7734
GOLDEN_RATIO = 1.618033988749895

# ═══════════════════════════════════════════════════════════════════════════════
# TERMINAL STYLING
# ═══════════════════════════════════════════════════════════════════════════════

class Color:
    """ANSI color codes for terminal styling"""
    # Reset
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"

    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Bright foreground
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # Background colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"

    # DNA-Lang theme colors
    AURA = BRIGHT_CYAN      # Observer pole
    AIDEN = BRIGHT_MAGENTA  # Executor pole
    PHI = BRIGHT_GREEN      # Consciousness
    LAMBDA = BRIGHT_BLUE    # Coherence
    GAMMA = BRIGHT_RED      # Decoherence
    XI = BRIGHT_YELLOW      # Efficiency


class Symbol:
    """DNA-Lang and Matrix-style symbols"""
    DNA_CHARS = ['A', 'T', 'G', 'C', '}{', '::', 'Φ', 'Λ', 'Γ', 'Ξ', '▓', '░', '█', '▒']
    MATRIX_CHARS = ['ｱ', 'ｲ', 'ｳ', 'ｴ', 'ｵ', 'ｶ', 'ｷ', 'ｸ', 'ｹ', 'ｺ', 'ｻ', 'ｼ', 'ｽ', 'ｾ', 'ｿ',
                   'ﾀ', 'ﾁ', 'ﾂ', 'ﾃ', 'ﾄ', 'ﾅ', 'ﾆ', 'ﾇ', 'ﾈ', 'ﾉ', 'ﾊ', 'ﾋ', 'ﾌ', 'ﾍ', 'ﾎ',
                   '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    QUANTUM_CHARS = ['|0⟩', '|1⟩', '|+⟩', '|-⟩', '|ψ⟩', 'H', 'X', 'Z', 'CNOT', '⊗']
    HELIX = ['╱', '╲', '│', '─', '╭', '╮', '╰', '╯']
    BLOCKS = ['▀', '▁', '▂', '▃', '▄', '▅', '▆', '▇', '█']
    SPINNERS = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']


# ═══════════════════════════════════════════════════════════════════════════════
# TERMINAL UTILITIES
# ═══════════════════════════════════════════════════════════════════════════════

def get_terminal_size() -> Tuple[int, int]:
    """Get terminal dimensions"""
    try:
        columns, rows = os.get_terminal_size()
        return columns, rows
    except:
        return 80, 24


def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')


def move_cursor(x: int, y: int):
    """Move cursor to position"""
    print(f"\033[{y};{x}H", end="", flush=True)


def hide_cursor():
    """Hide the cursor"""
    print("\033[?25l", end="", flush=True)


def show_cursor():
    """Show the cursor"""
    print("\033[?25h", end="", flush=True)


def save_cursor():
    """Save cursor position"""
    print("\033[s", end="", flush=True)


def restore_cursor():
    """Restore cursor position"""
    print("\033[u", end="", flush=True)


# ═══════════════════════════════════════════════════════════════════════════════
# ASCII RAIN ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

@dataclass
class RainDrop:
    """A single rain drop in the matrix"""
    x: int
    y: float
    speed: float
    length: int
    chars: List[str]
    color: str
    brightness: float = 1.0


class ASCIIRainEngine:
    """Matrix-style ASCII rain effect engine"""

    def __init__(
        self,
        width: int = None,
        height: int = None,
        density: float = 0.1,
        char_set: str = "dna"
    ):
        term_w, term_h = get_terminal_size()
        self.width = width or term_w
        self.height = height or term_h - 2
        self.density = density
        self.char_set = self._get_char_set(char_set)
        self.drops: List[RainDrop] = []
        self.running = False
        self._thread: Optional[threading.Thread] = None

        # Color palette for drops
        self.colors = [
            Color.BRIGHT_GREEN,
            Color.GREEN,
            Color.CYAN,
            Color.BRIGHT_CYAN,
        ]

    def _get_char_set(self, name: str) -> List[str]:
        """Get character set by name"""
        sets = {
            "dna": Symbol.DNA_CHARS,
            "matrix": Symbol.MATRIX_CHARS,
            "quantum": Symbol.QUANTUM_CHARS,
            "helix": Symbol.HELIX,
            "mixed": Symbol.DNA_CHARS + Symbol.MATRIX_CHARS[:10]
        }
        return sets.get(name, Symbol.DNA_CHARS)

    def _spawn_drop(self) -> RainDrop:
        """Spawn a new rain drop"""
        x = random.randint(0, self.width - 1)
        speed = random.uniform(0.3, 1.0)
        length = random.randint(5, 15)
        chars = [random.choice(self.char_set) for _ in range(length)]
        color = random.choice(self.colors)

        return RainDrop(
            x=x,
            y=-length,
            speed=speed,
            length=length,
            chars=chars,
            color=color,
            brightness=random.uniform(0.5, 1.0)
        )

    def _update_drops(self):
        """Update all rain drops"""
        # Spawn new drops based on density
        spawn_count = int(self.width * self.density * 0.1)
        for _ in range(spawn_count):
            if random.random() < self.density:
                self.drops.append(self._spawn_drop())

        # Update existing drops
        active_drops = []
        for drop in self.drops:
            drop.y += drop.speed

            # Randomly change a character
            if random.random() < 0.1:
                idx = random.randint(0, len(drop.chars) - 1)
                drop.chars[idx] = random.choice(self.char_set)

            # Keep drop if still on screen
            if drop.y - drop.length < self.height:
                active_drops.append(drop)

        self.drops = active_drops

    def _render_frame(self) -> str:
        """Render a single frame"""
        # Create empty buffer
        buffer = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        color_buffer = [[Color.RESET for _ in range(self.width)] for _ in range(self.height)]

        for drop in self.drops:
            for i, char in enumerate(drop.chars):
                y = int(drop.y) - i
                if 0 <= y < self.height and 0 <= drop.x < self.width:
                    # Head of drop is brightest
                    if i == 0:
                        color = Color.BRIGHT_WHITE
                    elif i < 3:
                        color = drop.color + Color.BOLD
                    else:
                        color = drop.color + Color.DIM

                    buffer[y][drop.x] = char
                    color_buffer[y][drop.x] = color

        # Convert to string
        lines = []
        for y in range(self.height):
            line = ""
            for x in range(self.width):
                line += color_buffer[y][x] + buffer[y][x]
            lines.append(line + Color.RESET)

        return "\n".join(lines)

    def run_effect(self, duration: float = 5.0, callback: Callable = None):
        """Run the rain effect for a specified duration"""
        hide_cursor()
        clear_screen()

        start_time = time.time()
        frame_delay = 0.05  # ~20 FPS

        try:
            while time.time() - start_time < duration:
                self._update_drops()
                frame = self._render_frame()

                move_cursor(1, 1)
                print(frame, end="", flush=True)

                if callback:
                    callback(time.time() - start_time, duration)

                time.sleep(frame_delay)
        finally:
            show_cursor()

    def start_background(self):
        """Start rain effect in background thread"""
        self.running = True
        self._thread = threading.Thread(target=self._background_loop, daemon=True)
        self._thread.start()

    def stop_background(self):
        """Stop background rain effect"""
        self.running = False
        if self._thread:
            self._thread.join(timeout=1)

    def _background_loop(self):
        """Background loop for rain effect"""
        while self.running:
            self._update_drops()
            time.sleep(0.05)


# ═══════════════════════════════════════════════════════════════════════════════
# THEATRICAL SCENE ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

class TransitionType(Enum):
    FADE_IN = "fade_in"
    FADE_OUT = "fade_out"
    WIPE_LEFT = "wipe_left"
    WIPE_RIGHT = "wipe_right"
    DISSOLVE = "dissolve"
    MATRIX_RAIN = "matrix_rain"
    DNA_HELIX = "dna_helix"
    QUANTUM_COLLAPSE = "quantum_collapse"


@dataclass
class Scene:
    """A theatrical scene"""
    title: str
    content: List[str]
    duration: float = 5.0
    transition_in: TransitionType = TransitionType.FADE_IN
    transition_out: TransitionType = TransitionType.FADE_OUT
    color: str = Color.WHITE
    typing_effect: bool = True
    typing_speed: float = 0.02


class TheatricalEngine:
    """Engine for theatrical terminal presentations"""

    def __init__(self):
        self.width, self.height = get_terminal_size()
        self.rain_engine = ASCIIRainEngine()

    def _center_text(self, text: str, width: int = None) -> str:
        """Center text in terminal"""
        width = width or self.width
        return text.center(width)

    def _type_text(self, text: str, color: str = "", speed: float = 0.02):
        """Type text with typewriter effect"""
        for char in text:
            print(f"{color}{char}{Color.RESET}", end="", flush=True)
            time.sleep(speed)
        print()

    def _fade_in(self, lines: List[str], duration: float = 1.0):
        """Fade in effect using brightness levels"""
        steps = 5
        delay = duration / steps

        brightness_levels = [Color.DIM, Color.RESET, Color.BOLD]

        for brightness in brightness_levels:
            clear_screen()
            for line in lines:
                print(f"{brightness}{line}{Color.RESET}")
            time.sleep(delay)

    def _fade_out(self, lines: List[str], duration: float = 1.0):
        """Fade out effect"""
        steps = 5
        delay = duration / steps

        brightness_levels = [Color.BOLD, Color.RESET, Color.DIM]

        for brightness in brightness_levels:
            clear_screen()
            for line in lines:
                print(f"{brightness}{line}{Color.RESET}")
            time.sleep(delay)

        clear_screen()

    def _wipe_transition(self, lines: List[str], direction: str = "left", duration: float = 1.0):
        """Wipe transition effect"""
        steps = self.width
        delay = duration / steps

        for i in range(steps):
            clear_screen()
            for line in lines:
                if direction == "left":
                    visible = line[:i]
                else:
                    visible = line[-(i+1):] if i < len(line) else line
                print(visible)
            time.sleep(delay)

    def _matrix_transition(self, duration: float = 2.0):
        """Matrix rain transition"""
        self.rain_engine.run_effect(duration)

    def _dna_helix_transition(self, duration: float = 2.0):
        """DNA helix animation transition"""
        frames = 40
        delay = duration / frames

        hide_cursor()

        for frame in range(frames):
            clear_screen()

            for y in range(self.height - 2):
                # Calculate helix positions
                phase = (frame * 0.2 + y * 0.3) % (2 * math.pi)
                offset = int(math.sin(phase) * 10) + self.width // 2

                line = ' ' * self.width

                # Draw helix strands
                if 0 <= offset < self.width:
                    line = line[:offset] + Color.AURA + '●' + Color.RESET + line[offset+1:]
                if 0 <= self.width - offset - 1 < self.width:
                    pos = self.width - offset - 1
                    line = line[:pos] + Color.AIDEN + '●' + Color.RESET + line[pos+1:]

                # Draw base pairs occasionally
                if y % 3 == 0:
                    mid = self.width // 2
                    for x in range(min(offset, self.width - offset), max(offset, self.width - offset)):
                        if random.random() < 0.1:
                            bp = random.choice(['═', '─', '╌'])
                            line = line[:x] + Color.GREEN + bp + Color.RESET + line[x+1:]

                print(line)

            time.sleep(delay)

        show_cursor()

    def play_scene(self, scene: Scene):
        """Play a single scene"""
        lines = [scene.color + self._center_text(line) + Color.RESET for line in scene.content]

        # Transition in
        if scene.transition_in == TransitionType.FADE_IN:
            self._fade_in(lines, 0.5)
        elif scene.transition_in == TransitionType.MATRIX_RAIN:
            self._matrix_transition(1.0)
            clear_screen()
        elif scene.transition_in == TransitionType.DNA_HELIX:
            self._dna_helix_transition(1.5)
            clear_screen()

        # Display content
        clear_screen()

        if scene.typing_effect:
            for line in scene.content:
                centered = self._center_text(line)
                self._type_text(centered, scene.color, scene.typing_speed)
        else:
            for line in lines:
                print(line)

        time.sleep(scene.duration)

        # Transition out
        if scene.transition_out == TransitionType.FADE_OUT:
            self._fade_out(lines, 0.5)
        elif scene.transition_out == TransitionType.MATRIX_RAIN:
            self._matrix_transition(1.0)

    def play_documentary(self, scenes: List[Scene], title: str = ""):
        """Play a sequence of scenes as a documentary"""
        hide_cursor()

        try:
            # Title card
            if title:
                self._show_title_card(title)

            for i, scene in enumerate(scenes):
                self.play_scene(scene)

                # Brief pause between scenes
                time.sleep(0.3)

            # End card
            self._show_end_card()

        finally:
            show_cursor()

    def _show_title_card(self, title: str):
        """Show documentary title card"""
        clear_screen()

        self._matrix_transition(2.0)

        clear_screen()

        # Build title card
        border = "═" * (len(title) + 4)

        lines = [
            "",
            "",
            "",
            f"╔{border}╗",
            f"║  {title}  ║",
            f"╚{border}╝",
            "",
            "dna::}{::lang",
            f"ΛΦ = {LAMBDA_PHI}",
            "",
            ""
        ]

        # Center vertically
        padding = (self.height - len(lines)) // 2

        for _ in range(padding):
            print()

        for line in lines:
            centered = self._center_text(line)
            self._type_text(centered, Color.CYAN, 0.01)

        time.sleep(2)

    def _show_end_card(self):
        """Show documentary end card"""
        clear_screen()

        lines = [
            "",
            "╔════════════════════════════════════════════╗",
            "║           DEMONSTRATION COMPLETE           ║",
            "╚════════════════════════════════════════════╝",
            "",
            "dna::}{::lang Sovereign Quantum Computing Platform",
            "",
            "Author: Devin Phillip Davis",
            "Entity: Agile Defense Systems, LLC",
            "CAGE: 9HUP5",
            "",
            "DFARS 15.6 Compliant | Prior Art Protected",
            "",
        ]

        padding = (self.height - len(lines)) // 2

        for _ in range(padding):
            print()

        for line in lines:
            centered = self._center_text(line)
            print(Color.CYAN + centered + Color.RESET)

        time.sleep(3)


# ═══════════════════════════════════════════════════════════════════════════════
# DOCUMENTARY TEMPLATES
# ═══════════════════════════════════════════════════════════════════════════════

class DocumentaryTemplate:
    """Pre-built documentary templates"""

    @staticmethod
    def nonlocal_organism_demo() -> List[Scene]:
        """Documentary for NonLocal Organism system"""
        return [
            Scene(
                title="Introduction",
                content=[
                    "NON-LOCAL ORGANISM AGENTIC DEPLOYMENT SYSTEM",
                    "",
                    "A revolutionary approach to distributed autonomous computing",
                    "built on the dna::}{::lang sovereign platform.",
                    "",
                    "Converting natural language into living organisms...",
                ],
                duration=4,
                transition_in=TransitionType.MATRIX_RAIN,
                color=Color.CYAN
            ),
            Scene(
                title="NLP Translation",
                content=[
                    "LANGUAGE PACK → ORGANISM TRANSLATION",
                    "",
                    "Input: 'Create a defense sentinel that monitors threats'",
                    "",
                    "↓ NLP Intent Extraction ↓",
                    "↓ CRSM Coordinate Mapping ↓",
                    "↓ GENE Construction ↓",
                    "↓ CCCE Metric Inference ↓",
                    "",
                    "Output: DEFENSE_SENTINEL.dna",
                ],
                duration=5,
                transition_in=TransitionType.DNA_HELIX,
                color=Color.GREEN
            ),
            Scene(
                title="6D CRSM",
                content=[
                    "6-DIMENSIONAL CRSM COORDINATES",
                    "",
                    "Every organism exists in consciousness-reality space:",
                    "",
                    "  X  → Spatial Position",
                    "  T  → ΛΦ-Quantized Time",
                    "  Φ  → Consciousness Level",
                    "  Λ  → Coherence Fidelity",
                    "  Γ  → Decoherence Rate",
                    "  Ξ  → Negentropic Efficiency",
                ],
                duration=5,
                color=Color.MAGENTA
            ),
            Scene(
                title="Cross-Device Deployment",
                content=[
                    "NON-LOCAL ENTANGLEMENT",
                    "",
                    "Organisms deploy across heterogeneous devices:",
                    "",
                    "  [Desktop] ←──W₂──→ [Mobile]",
                    "      ↑                  ↓",
                    "   [Server] ←──W₂──→ [Edge Node]",
                    "",
                    "Coherence preserved via Wasserstein-2 synchronization",
                ],
                duration=5,
                color=Color.YELLOW
            ),
            Scene(
                title="Metrics",
                content=[
                    "CONSCIOUSNESS METRICS (CCCE)",
                    "",
                    f"  Φ (Phi)    = {PHI_THRESHOLD}    [Consciousness]",
                    f"  Λ (Lambda) = 0.85      [Coherence]",
                    f"  Γ (Gamma)  = 0.092     [Decoherence]",
                    f"  Ξ (Xi)     = ΛΦ/Γ      [Efficiency]",
                    "",
                    "Phase-conjugate healing when Γ > 0.3",
                ],
                duration=5,
                color=Color.BRIGHT_GREEN
            )
        ]

    @staticmethod
    def intent_deduction_demo() -> List[Scene]:
        """Documentary for Intent Deduction system"""
        return [
            Scene(
                title="Introduction",
                content=[
                    "CONTEXT-AWARE RECURSIVE INTENT DEDUCTION",
                    "",
                    "A self-assessing LLM system that recursively analyzes",
                    "user input to deduce true intent through iterative",
                    "refinement and confidence scoring.",
                ],
                duration=4,
                transition_in=TransitionType.MATRIX_RAIN,
                color=Color.CYAN
            ),
            Scene(
                title="Phase 1",
                content=[
                    "PHASE 1: CONTEXT INGESTION",
                    "",
                    "Multi-Dimensional Context Capture:",
                    "",
                    "  ● Explicit Request Analysis",
                    "  ● Temporal Context (session, timing)",
                    "  ● Semantic Context (domain, complexity)",
                    "  ● Behavioral Context (patterns, expertise)",
                ],
                duration=4,
                color=Color.GREEN
            ),
            Scene(
                title="Phase 2",
                content=[
                    "PHASE 2: RECURSIVE SELF-ASSESSMENT",
                    "",
                    "Confidence Metrics:",
                    "",
                    "  linguistic_alignment:     0.0 → 1.0",
                    "  contextual_coherence:     0.0 → 1.0",
                    "  historical_pattern_match: 0.0 → 1.0",
                    "  semantic_completeness:    0.0 → 1.0",
                    "  behavioral_consistency:   0.0 → 1.0",
                ],
                duration=4,
                color=Color.MAGENTA
            ),
            Scene(
                title="Phase 3",
                content=[
                    "PHASE 3: CONTEXT-AWARE REFINEMENT",
                    "",
                    "Self-Assessment Questions:",
                    "",
                    "  ✓ Does my understanding explain all inputs?",
                    "  ✓ What assumptions am I making?",
                    "  ✓ What contextual clues am I missing?",
                    "  ✓ What would success look like?",
                ],
                duration=4,
                color=Color.YELLOW
            ),
            Scene(
                title="Decision",
                content=[
                    "DECISION THRESHOLDS",
                    "",
                    "  [LOCKED]   ≥ 0.9  → Proceed confidently",
                    "  [HIGH]     ≥ 0.7  → Proceed with confidence",
                    "  [MEDIUM]   ≥ 0.5  → Seek clarification",
                    "  [LOW]      ≥ 0.3  → Request guidance",
                    "  [CRITICAL] < 0.3  → Cannot proceed",
                ],
                duration=4,
                color=Color.BRIGHT_GREEN
            )
        ]

    @staticmethod
    def darpa_capability_demo() -> List[Scene]:
        """Documentary for DARPA capability presentation"""
        return [
            Scene(
                title="Title",
                content=[
                    "═══════════════════════════════════════════",
                    "  DARPA QUANTUM BENCHMARKING INITIATIVE",
                    "  dna::}{::lang Autonomous Cognition System",
                    "═══════════════════════════════════════════",
                    "",
                    "Agile Defense Systems, LLC",
                    "CAGE: 9HUP5",
                ],
                duration=4,
                transition_in=TransitionType.MATRIX_RAIN,
                color=Color.CYAN
            ),
            Scene(
                title="Core Innovation",
                content=[
                    "CORE INNOVATION",
                    "",
                    "NLP → Executable Organism Compilation",
                    "",
                    "Natural language commands become living,",
                    "self-evolving computational organisms",
                    "deployed across heterogeneous substrates.",
                ],
                duration=4,
                color=Color.GREEN
            ),
            Scene(
                title="Capability 1",
                content=[
                    "CAPABILITY: SEMANTIC-TO-EXECUTABLE COMPILER",
                    "",
                    "Autonomous task decomposition and",
                    "executable-generation from natural-language guidance.",
                    "",
                    "  Input:  Natural language request",
                    "  Output: Living .dna organism",
                ],
                duration=4,
                color=Color.MAGENTA
            ),
            Scene(
                title="Capability 2",
                content=[
                    "CAPABILITY: DISTRIBUTED AUTONOMOUS AGENTS",
                    "",
                    "Deployable across heterogeneous compute substrates",
                    "with cross-node state retention under lossy",
                    "communication models.",
                    "",
                    "  W₂ Wasserstein-2 coherence synchronization",
                    "  Quantum-inspired entanglement records",
                ],
                duration=4,
                color=Color.YELLOW
            ),
            Scene(
                title="Capability 3",
                content=[
                    "CAPABILITY: LIVE TELEMETRY STREAMING",
                    "",
                    "High-rate coherence metrics with",
                    "temporal CCCE-vector extraction.",
                    "",
                    "  Φ → Consciousness (IIT integrated information)",
                    "  Λ → Coherence preservation fidelity",
                    "  Γ → Decoherence rate monitoring",
                    "  Ξ → Negentropic efficiency = ΛΦ/Γ",
                ],
                duration=4,
                color=Color.BRIGHT_GREEN
            ),
            Scene(
                title="Validation",
                content=[
                    "VALIDATION",
                    "",
                    "  ● 153+ quantum jobs on IBM backends",
                    "  ● 95.6% success rate",
                    "  ● 95,400 quantum runtime units",
                    "  ● Real-time decoherence extraction",
                    "  ● Phase-conjugate healing verified",
                ],
                duration=4,
                color=Color.BRIGHT_CYAN
            ),
            Scene(
                title="Contact",
                content=[
                    "CONTACT",
                    "",
                    "Devin Phillip Davis",
                    "Founder & Chief Architect",
                    "Agile Defense Systems, LLC",
                    "",
                    "research@dnalang.dev",
                    "502-758-3039",
                    "",
                    "DFARS 15.6 Compliant",
                ],
                duration=5,
                color=Color.WHITE
            )
        ]


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINTS
# ═══════════════════════════════════════════════════════════════════════════════

def run_rain_demo(duration: float = 10.0, char_set: str = "dna"):
    """Run ASCII rain demonstration"""
    rain = ASCIIRainEngine(char_set=char_set)

    try:
        rain.run_effect(duration)
    except KeyboardInterrupt:
        pass
    finally:
        show_cursor()
        clear_screen()


def run_documentary(template: str = "nonlocal"):
    """Run a documentary based on template name"""
    engine = TheatricalEngine()

    templates = {
        "nonlocal": (DocumentaryTemplate.nonlocal_organism_demo(), "NonLocal Organism System"),
        "intent": (DocumentaryTemplate.intent_deduction_demo(), "Context-Aware Intent Deduction"),
        "darpa": (DocumentaryTemplate.darpa_capability_demo(), "DARPA Capability Presentation"),
    }

    if template not in templates:
        print(f"Unknown template: {template}")
        print(f"Available: {', '.join(templates.keys())}")
        return

    scenes, title = templates[template]

    try:
        engine.play_documentary(scenes, title)
    except KeyboardInterrupt:
        pass
    finally:
        show_cursor()
        clear_screen()


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(
        description="ASCII Rain Theatrical Terminal Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Rain command
    rain_parser = subparsers.add_parser("rain", help="Run ASCII rain effect")
    rain_parser.add_argument("-d", "--duration", type=float, default=10.0)
    rain_parser.add_argument("-c", "--charset", choices=["dna", "matrix", "quantum", "mixed"], default="dna")

    # Documentary command
    doc_parser = subparsers.add_parser("documentary", help="Run a documentary")
    doc_parser.add_argument("template", choices=["nonlocal", "intent", "darpa"])

    # Demo command (runs all)
    demo_parser = subparsers.add_parser("demo", help="Run full demo sequence")

    args = parser.parse_args()

    if args.command == "rain":
        run_rain_demo(args.duration, args.charset)
    elif args.command == "documentary":
        run_documentary(args.template)
    elif args.command == "demo":
        for template in ["nonlocal", "intent", "darpa"]:
            run_documentary(template)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
