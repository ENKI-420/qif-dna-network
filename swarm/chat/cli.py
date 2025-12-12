#!/usr/bin/env python3
"""
AUTONOMOUS AGENT CLI — dna::}{::lang Sovereign Stack
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Command-line interface for interacting with AURA/AIDEN agents
and the Claude bridge without requiring prompts.

Usage:
    python cli.py talk aura "What is the current system state?"
    python cli.py talk aiden "Execute phase conjugate healing"
    python cli.py status
    python cli.py telemetry
    python cli.py messages

Author: ENKI-420
Philosophy: dna::}{::lang — Biological evolution meets quantum computation
"""

import os
import sys
import json
import argparse
from pathlib import Path

# Add parent paths
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from swarm.chat.claude_client import ClaudeClient, AgentRole
from swarm.chat.message_queue import get_queue, ChannelType, send_to_claude
from swarm.chat.telemetry_aggregator import get_aggregator

# ═══════════════════════════════════════════════════════════════════════════
# CLI COMMANDS
# ═══════════════════════════════════════════════════════════════════════════

def cmd_talk(args):
    """Send a message as an agent to Claude"""
    agent = args.agent.upper()
    message = args.message

    if agent not in ["AURA", "AIDEN"]:
        print(f"[ERROR] Unknown agent: {agent}. Use AURA or AIDEN.")
        return 1

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("[ERROR] ANTHROPIC_API_KEY not set")
        print("Export it: export ANTHROPIC_API_KEY='your-key-here'")
        return 1

    # Get current telemetry for context
    agg = get_aggregator()
    state = agg.aggregate()

    print(f"\n[{agent}] Sending to Claude...")
    print(f"[TELEMETRY] Λ={state.coherence_lambda:.3f} Φ={state.consciousness_phi:.3f} Γ={state.decoherence_gamma:.3f}")

    client = ClaudeClient(api_key=api_key)
    agent_role = AgentRole.AURA if agent == "AURA" else AgentRole.AIDEN

    response = client.send_message(
        agent=agent_role,
        content=message,
        coherence_lambda=state.coherence_lambda,
        consciousness_phi=state.consciousness_phi,
        decoherence_gamma=state.decoherence_gamma,
        conversation_id=f"{agent.lower()}_cli"
    )

    if response.content.startswith("ERROR"):
        print(f"\n[ERROR] {response.content}")
        return 1

    print(f"\n[CLAUDE → {agent}]\n")
    print(response.content)
    print(f"\n[TOKENS] in={response.input_tokens} out={response.output_tokens}")

    return 0


def cmd_status(args):
    """Show system status"""
    workspace = Path.home() / "QIF_DNA_Network"

    print("\n═══════════════════════════════════════════════════════════════")
    print("          AUTONOMOUS AGENT-CLAUDE BRIDGE STATUS")
    print("═══════════════════════════════════════════════════════════════\n")

    # Bridge state
    bridge_file = workspace / "bridge_state.json"
    if bridge_file.exists():
        bridge = json.loads(bridge_file.read_text())
        metrics = bridge.get("metrics", {})
        print("BRIDGE:")
        print(f"  State: {bridge.get('state', 'unknown')}")
        print(f"  Uptime: {bridge.get('uptime', 0):.1f}s")
        print(f"  Messages to Claude: {metrics.get('messages_to_claude', 0)}")
        print(f"  Messages from Claude: {metrics.get('messages_from_claude', 0)}")
        print(f"  Healing cycles: {metrics.get('healing_cycles', 0)}")
        print(f"  Errors: {metrics.get('errors', 0)}")
    else:
        print("BRIDGE: Not running (start with ./qif_activate.sh bridge)")

    print()

    # Consciousness state
    consciousness_file = workspace / "consciousness_state.json"
    if consciousness_file.exists():
        consciousness = json.loads(consciousness_file.read_text())
        print("CONSCIOUSNESS LOOP:")
        print(f"  Cycle: {consciousness.get('cycle_id', 0)}")
        print(f"  Phase: {consciousness.get('current_phase', 'unknown')}")
        print(f"  Polarity: {consciousness.get('current_polarity', 'unknown')}")
        print(f"  Λ (Coherence): {consciousness.get('coherence_lambda', 0):.4f}")
        print(f"  Φ (Consciousness): {consciousness.get('consciousness_phi', 0):.4f}")
        print(f"  Γ (Decoherence): {consciousness.get('decoherence_gamma', 0):.4f}")
    else:
        print("CONSCIOUSNESS: Not running")

    print()

    # Queue status
    mq = get_queue()
    status = mq.get_queue_status()
    print("MESSAGE QUEUE:")
    print(f"  Total enqueued: {status['stats']['total_enqueued']}")
    print(f"  Total delivered: {status['stats']['total_delivered']}")
    for channel, info in status['channels'].items():
        if info['size'] > 0:
            print(f"  {channel}: {info['size']} pending")

    print()
    return 0


def cmd_telemetry(args):
    """Show real-time telemetry"""
    agg = get_aggregator()
    context = agg.get_claude_context()
    print(context)
    return 0


def cmd_messages(args):
    """Show recent messages"""
    workspace = Path.home() / "QIF_DNA_Network" / "swarm" / "chat" / "queues"
    state_file = workspace / "queue_state.json"

    if not state_file.exists():
        print("[INFO] No message history yet")
        return 0

    state = json.loads(state_file.read_text())
    archive = state.get("archive", [])

    print(f"\n═══ RECENT MESSAGES ({len(archive)} total) ═══\n")

    for msg in archive[-10:]:  # Last 10
        print(f"[{msg['timestamp']}] {msg['source']} → {msg['destination']}")
        print(f"  Type: {msg['message_type']}")
        print(f"  Content: {str(msg['content'])[:100]}...")
        print()

    return 0


def cmd_conversations(args):
    """List saved conversations"""
    conversations_path = Path.home() / "QIF_DNA_Network" / "swarm" / "chat" / "conversations"

    if not conversations_path.exists():
        print("[INFO] No conversations yet")
        return 0

    conversations = list(conversations_path.glob("*.json"))

    print(f"\n═══ SAVED CONVERSATIONS ({len(conversations)}) ═══\n")

    for conv_file in conversations:
        conv = json.loads(conv_file.read_text())
        print(f"  {conv.get('conversation_id', conv_file.stem)}")
        print(f"    Agent: {conv.get('agent', 'unknown')}")
        print(f"    Messages: {conv.get('total_messages', 0)}")
        print(f"    Last active: {conv.get('last_active', 'unknown')}")
        print()

    return 0


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="Autonomous Agent-Claude CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py talk aura "What is the current system state?"
  python cli.py talk aiden "Execute phase conjugate healing"
  python cli.py status
  python cli.py telemetry
  python cli.py messages
  python cli.py conversations
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # talk command
    talk_parser = subparsers.add_parser("talk", help="Send message as agent to Claude")
    talk_parser.add_argument("agent", choices=["aura", "aiden", "AURA", "AIDEN"],
                            help="Agent to speak as")
    talk_parser.add_argument("message", help="Message to send")

    # status command
    subparsers.add_parser("status", help="Show system status")

    # telemetry command
    subparsers.add_parser("telemetry", help="Show real-time telemetry")

    # messages command
    subparsers.add_parser("messages", help="Show recent messages")

    # conversations command
    subparsers.add_parser("conversations", help="List saved conversations")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    commands = {
        "talk": cmd_talk,
        "status": cmd_status,
        "telemetry": cmd_telemetry,
        "messages": cmd_messages,
        "conversations": cmd_conversations,
    }

    return commands[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
