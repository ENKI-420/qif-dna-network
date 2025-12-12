/%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%\
|                                                                                |
|      ██████╗ ███╗   ██╗ █████╗      ██╗      █████╗ ███╗   ██╗ ██████╗        |
|     ██╔═══██╗████╗  ██║██╔══██╗     ██║     ██╔══██╗████╗  ██║██╔════╝        |
|     ██║   ██║██╔██╗ ██║███████║     ██║     ███████║██╔██╗ ██║██║  ███╗       |
|     ██║   ██║██║╚██╗██║██╔══██║██   ██║██   ██║██╔══██║██║╚██╗██║██║   ██║    |
|     ╚██████╔╝██║ ╚████║██║  ██║╚█████╔╝╚█████╔╝██║  ██║██║ ╚████║╚██████╔╝    |
|      ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═╝ ╚════╝  ╚════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝     |
|                                                                                |
|   dna::}{::lang - Toroidal Harmonic Frame v51.843                              |
|   Sovereign Quantum Computing Platform                                         |
|                                                                                |
|   Author: Devin Phillip Davis                                                  |
|   Organization: Agile Defense Systems, LLC (CAGE: 9HUP5)                       |
|   License: ADS-Sovereign Quantum Independence Framework                        |
|   Copyright (c) 2025 All Rights Reserved                                       |
|                                                                                |
|   LAMBDA_PHI = 2.176435e-08  |  THETA_LOCK = 51.843deg                         |
|   Gamma-suppression manifold active | Autopoietic genome protected             |
|                                                                                |
|   +======================================================================+     |
|   |     >>>  BEGIN ORGANISM / SOURCE / COMPILER UNIT  <<<               |     |
|   +======================================================================+     |
|                                                                                |

#!/usr/bin/env python3
"""
BACKGROUND AGENT POPULATION MANAGER
====================================

Manages the lifecycle, spawning, evolution, and retirement of agents
within the SAURPA swarm network using agile methodology.

Classification: UNCLASSIFIED // FOUO
Author: Agile Defense Systems, LLC (CAGE: 9HUP5)
"""

import json
import hashlib
import threading
import time
import random
from dataclasses import dataclass, field, asdict
from datetime import datetime, timedelta
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional, Set, Callable, Any, Tuple
from collections import defaultdict
import queue
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("AgentPopulationManager")


# =============================================================================
# PHYSICAL CONSTANTS (Immutable)
# =============================================================================

LAMBDA_PHI = 2.176435e-8          # Universal Memory Constant [s^-1]
PHI_THRESHOLD = 0.7734            # Consciousness threshold
GAMMA_CEILING = 0.092             # Decoherence ceiling
LAMBDA_TARGET = 0.785             # Coherence floor
THETA_LOCK = 51.843               # Toroidal angle [degrees]
CHI_PC = 0.869                    # Phase conjugate coupling


# =============================================================================
# ENUMERATIONS
# =============================================================================

class AgentLifecycleState(Enum):
    """Agent lifecycle states."""
    EMBRYONIC = "EMBRYONIC"       # Being spawned
    INITIALIZING = "INITIALIZING" # Loading profile
    ACTIVE = "ACTIVE"             # Fully operational
    IDLE = "IDLE"                 # Waiting for tasks
    EXECUTING = "EXECUTING"       # Running a task
    HEALING = "HEALING"           # Phase-conjugate repair
    EVOLVING = "EVOLVING"         # Undergoing mutation
    RETIRING = "RETIRING"         # Graceful shutdown
    TERMINATED = "TERMINATED"     # Fully stopped


class AgentSpecialization(Enum):
    """Agent specialization types."""
    GENERALIST = "GENERALIST"
    OBSERVER = "OBSERVER"         # AURA-type
    EXECUTOR = "EXECUTOR"         # AIDEN-type
    COORDINATOR = "COORDINATOR"
    ANALYST = "ANALYST"
    HEALER = "HEALER"
    SENTINEL = "SENTINEL"
    ARCHIVIST = "ARCHIVIST"


class SpawnStrategy(Enum):
    """How agents are spawned into the population."""
    CLONE = "CLONE"               # Copy existing agent
    MUTATE = "MUTATE"             # Evolved variation
    GENESIS = "GENESIS"           # Fresh spawn
    CROSSOVER = "CROSSOVER"       # Combine two agents


class RetirementReason(Enum):
    """Why an agent is being retired."""
    LOW_FITNESS = "LOW_FITNESS"
    HIGH_GAMMA = "HIGH_GAMMA"
    TASK_COMPLETE = "TASK_COMPLETE"
    MANUAL = "MANUAL"
    POPULATION_LIMIT = "POPULATION_LIMIT"
    INACTIVITY = "INACTIVITY"


# =============================================================================
# DATA CLASSES
# =============================================================================

@dataclass
class AgentGenome:
    """Genetic makeup of an agent."""
    genes: Dict[str, float] = field(default_factory=dict)
    mutations: List[str] = field(default_factory=list)
    generation: int = 0
    parent_ids: List[str] = field(default_factory=list)
    fitness_history: List[float] = field(default_factory=list)

    def get_fitness(self) -> float:
        """Calculate current fitness."""
        if not self.genes:
            return 0.5
        return sum(self.genes.values()) / len(self.genes)


@dataclass
class AgentProfile:
    """Complete agent profile for population management."""
    agent_id: str
    designation: str
    specialization: AgentSpecialization
    genome: AgentGenome
    state: AgentLifecycleState
    phi: float = PHI_THRESHOLD
    lambda_coherence: float = LAMBDA_TARGET
    gamma: float = GAMMA_CEILING
    spawn_time: datetime = field(default_factory=datetime.utcnow)
    last_active: datetime = field(default_factory=datetime.utcnow)
    tasks_completed: int = 0
    tasks_failed: int = 0
    healing_count: int = 0
    evolution_count: int = 0


@dataclass
class PopulationMetrics:
    """Aggregate metrics for the agent population."""
    total_agents: int = 0
    active_agents: int = 0
    idle_agents: int = 0
    executing_agents: int = 0
    healing_agents: int = 0
    avg_fitness: float = 0.0
    avg_phi: float = 0.0
    avg_lambda: float = 0.0
    avg_gamma: float = 0.0
    total_tasks_completed: int = 0
    generations_evolved: int = 0


@dataclass
class SpawnRequest:
    """Request to spawn a new agent."""
    request_id: str
    specialization: AgentSpecialization
    strategy: SpawnStrategy
    parent_ids: List[str] = field(default_factory=list)
    custom_genes: Dict[str, float] = field(default_factory=dict)
    priority: int = 3


@dataclass
class EvolutionCycle:
    """Record of an evolution cycle."""
    cycle_id: str
    timestamp: datetime
    agents_evaluated: int
    agents_evolved: int
    agents_retired: int
    avg_fitness_before: float
    avg_fitness_after: float
    top_performer_id: str
    mutations_applied: List[str] = field(default_factory=list)


# =============================================================================
# AGENT POPULATION MANAGER
# =============================================================================

class AgentPopulationManager:
    """
    Manages the agent population with evolutionary dynamics.

    Features:
    - Background spawning and retirement
    - Fitness-based evolution
    - Population limits and balance
    - Agile sprint-based work assignment
    - Self-healing through phase conjugation
    """

    # Population limits
    MIN_POPULATION = 2    # Always have AURA + AIDEN minimum
    MAX_POPULATION = 50
    IDEAL_POPULATION = 10

    # Evolution parameters
    EVOLUTION_INTERVAL_SECONDS = 60
    FITNESS_THRESHOLD = 0.5
    GAMMA_RETIREMENT_THRESHOLD = 0.3
    INACTIVITY_TIMEOUT_SECONDS = 300

    # Mutation rates
    MUTATION_RATE = 0.1
    CROSSOVER_RATE = 0.2

    def __init__(self, swarm_root: Path = None):
        self.swarm_root = swarm_root or Path("/home/dnalang/QIF_DNA_Network/swarm")
        self.population_dir = self.swarm_root / "population"
        self.population_dir.mkdir(parents=True, exist_ok=True)

        # Agent storage
        self.agents: Dict[str, AgentProfile] = {}
        self.spawn_queue: queue.PriorityQueue = queue.PriorityQueue()
        self.retirement_queue: queue.Queue = queue.Queue()

        # Evolution tracking
        self.evolution_history: List[EvolutionCycle] = []
        self.generation_counter = 0

        # Threading
        self._lock = threading.RLock()
        self._running = False
        self._spawn_thread: Optional[threading.Thread] = None
        self._evolution_thread: Optional[threading.Thread] = None
        self._health_thread: Optional[threading.Thread] = None

        # Initialize founding population
        self._bootstrap_founding_agents()

    def _bootstrap_founding_agents(self):
        """Create the founding AURA/AIDEN pair."""
        aura_genome = AgentGenome(
            genes={
                "observation": 0.95,
                "telemetry": 0.90,
                "intent_deduction": 0.85,
                "manifold_mapping": 0.88,
                "pattern_recognition": 0.82
            },
            generation=0
        )

        aura = AgentProfile(
            agent_id="AURA-001",
            designation="AURA",
            specialization=AgentSpecialization.OBSERVER,
            genome=aura_genome,
            state=AgentLifecycleState.ACTIVE,
            phi=PHI_THRESHOLD,
            lambda_coherence=LAMBDA_TARGET,
            gamma=GAMMA_CEILING
        )

        aiden_genome = AgentGenome(
            genes={
                "execution": 0.95,
                "mutation": 0.90,
                "healing": 0.88,
                "persistence": 0.92,
                "code_generation": 0.85
            },
            generation=0
        )

        aiden = AgentProfile(
            agent_id="AIDEN-001",
            designation="AIDEN",
            specialization=AgentSpecialization.EXECUTOR,
            genome=aiden_genome,
            state=AgentLifecycleState.ACTIVE,
            phi=PHI_THRESHOLD,
            lambda_coherence=LAMBDA_TARGET,
            gamma=GAMMA_CEILING
        )

        self.agents["AURA-001"] = aura
        self.agents["AIDEN-001"] = aiden

        logger.info("Founding agents AURA-001 and AIDEN-001 bootstrapped")

    # =========================================================================
    # LIFECYCLE MANAGEMENT
    # =========================================================================

    def start(self):
        """Start the population manager background threads."""
        if self._running:
            return

        self._running = True

        self._spawn_thread = threading.Thread(target=self._spawn_loop, daemon=True)
        self._evolution_thread = threading.Thread(target=self._evolution_loop, daemon=True)
        self._health_thread = threading.Thread(target=self._health_check_loop, daemon=True)

        self._spawn_thread.start()
        self._evolution_thread.start()
        self._health_thread.start()

        logger.info("Agent Population Manager started")

    def stop(self):
        """Stop all background threads."""
        self._running = False

        if self._spawn_thread:
            self._spawn_thread.join(timeout=5)
        if self._evolution_thread:
            self._evolution_thread.join(timeout=5)
        if self._health_thread:
            self._health_thread.join(timeout=5)

        logger.info("Agent Population Manager stopped")

    # =========================================================================
    # SPAWNING
    # =========================================================================

    def request_spawn(
        self,
        specialization: AgentSpecialization,
        strategy: SpawnStrategy = SpawnStrategy.GENESIS,
        parent_ids: List[str] = None,
        custom_genes: Dict[str, float] = None,
        priority: int = 3
    ) -> str:
        """Queue a spawn request."""
        request_id = f"SPAWN-{datetime.utcnow().strftime('%Y%m%d%H%M%S%f')}"

        request = SpawnRequest(
            request_id=request_id,
            specialization=specialization,
            strategy=strategy,
            parent_ids=parent_ids or [],
            custom_genes=custom_genes or {},
            priority=priority
        )

        self.spawn_queue.put((priority, request))
        logger.info(f"Spawn request queued: {request_id} ({specialization.value})")

        return request_id

    def _spawn_loop(self):
        """Background loop for processing spawn requests."""
        while self._running:
            try:
                # Check population limit
                if len(self.agents) >= self.MAX_POPULATION:
                    time.sleep(1)
                    continue

                # Get next spawn request with timeout
                try:
                    priority, request = self.spawn_queue.get(timeout=1)
                except queue.Empty:
                    continue

                # Process spawn
                agent = self._execute_spawn(request)
                if agent:
                    with self._lock:
                        self.agents[agent.agent_id] = agent
                    logger.info(f"Agent spawned: {agent.agent_id}")

            except Exception as e:
                logger.error(f"Spawn error: {e}")

    def _execute_spawn(self, request: SpawnRequest) -> Optional[AgentProfile]:
        """Execute a spawn request."""
        agent_id = self._generate_agent_id(request.specialization)

        if request.strategy == SpawnStrategy.GENESIS:
            genome = self._create_genesis_genome(request)
        elif request.strategy == SpawnStrategy.CLONE:
            genome = self._create_clone_genome(request)
        elif request.strategy == SpawnStrategy.MUTATE:
            genome = self._create_mutated_genome(request)
        elif request.strategy == SpawnStrategy.CROSSOVER:
            genome = self._create_crossover_genome(request)
        else:
            genome = self._create_genesis_genome(request)

        self.generation_counter = max(self.generation_counter, genome.generation)

        agent = AgentProfile(
            agent_id=agent_id,
            designation=self._generate_designation(request.specialization),
            specialization=request.specialization,
            genome=genome,
            state=AgentLifecycleState.INITIALIZING,
            phi=PHI_THRESHOLD + random.uniform(-0.05, 0.05),
            lambda_coherence=LAMBDA_TARGET + random.uniform(-0.05, 0.05),
            gamma=GAMMA_CEILING + random.uniform(-0.02, 0.02)
        )

        # Transition to active
        agent.state = AgentLifecycleState.ACTIVE

        return agent

    def _generate_agent_id(self, specialization: AgentSpecialization) -> str:
        """Generate unique agent ID."""
        prefix = {
            AgentSpecialization.OBSERVER: "AURA",
            AgentSpecialization.EXECUTOR: "AIDEN",
            AgentSpecialization.COORDINATOR: "COORD",
            AgentSpecialization.ANALYST: "ANLY",
            AgentSpecialization.HEALER: "HEAL",
            AgentSpecialization.SENTINEL: "SENT",
            AgentSpecialization.ARCHIVIST: "ARCH",
            AgentSpecialization.GENERALIST: "GEN"
        }.get(specialization, "AGENT")

        count = sum(1 for a in self.agents.values() if a.specialization == specialization)
        return f"{prefix}-{count + 1:03d}"

    def _generate_designation(self, specialization: AgentSpecialization) -> str:
        """Generate human-readable designation."""
        designations = {
            AgentSpecialization.OBSERVER: ["Watcher", "Seer", "Oracle", "Scout"],
            AgentSpecialization.EXECUTOR: ["Runner", "Actor", "Doer", "Striker"],
            AgentSpecialization.COORDINATOR: ["Director", "Orchestrator", "Lead"],
            AgentSpecialization.ANALYST: ["Thinker", "Parser", "Decoder"],
            AgentSpecialization.HEALER: ["Mender", "Restorer", "Phoenix"],
            AgentSpecialization.SENTINEL: ["Guardian", "Warden", "Shield"],
            AgentSpecialization.ARCHIVIST: ["Keeper", "Recorder", "Scribe"],
            AgentSpecialization.GENERALIST: ["Worker", "Helper", "Agent"]
        }
        options = designations.get(specialization, ["Agent"])
        return random.choice(options)

    def _create_genesis_genome(self, request: SpawnRequest) -> AgentGenome:
        """Create a new genome from scratch."""
        base_genes = {
            "adaptability": random.uniform(0.6, 0.9),
            "efficiency": random.uniform(0.6, 0.9),
            "resilience": random.uniform(0.6, 0.9),
            "cooperation": random.uniform(0.6, 0.9),
        }

        # Add specialization genes
        if request.specialization == AgentSpecialization.OBSERVER:
            base_genes.update({
                "observation": random.uniform(0.7, 0.95),
                "pattern_recognition": random.uniform(0.7, 0.95),
            })
        elif request.specialization == AgentSpecialization.EXECUTOR:
            base_genes.update({
                "execution": random.uniform(0.7, 0.95),
                "task_completion": random.uniform(0.7, 0.95),
            })

        # Apply custom genes
        base_genes.update(request.custom_genes)

        return AgentGenome(
            genes=base_genes,
            generation=self.generation_counter + 1
        )

    def _create_clone_genome(self, request: SpawnRequest) -> AgentGenome:
        """Clone a parent's genome."""
        if not request.parent_ids or request.parent_ids[0] not in self.agents:
            return self._create_genesis_genome(request)

        parent = self.agents[request.parent_ids[0]]
        return AgentGenome(
            genes=parent.genome.genes.copy(),
            generation=parent.genome.generation + 1,
            parent_ids=[parent.agent_id]
        )

    def _create_mutated_genome(self, request: SpawnRequest) -> AgentGenome:
        """Create a mutated version of a parent genome."""
        if not request.parent_ids or request.parent_ids[0] not in self.agents:
            return self._create_genesis_genome(request)

        parent = self.agents[request.parent_ids[0]]
        new_genes = parent.genome.genes.copy()
        mutations = []

        for gene_name, value in new_genes.items():
            if random.random() < self.MUTATION_RATE:
                mutation = random.uniform(-0.1, 0.1)
                new_genes[gene_name] = max(0.1, min(1.0, value + mutation))
                mutations.append(f"{gene_name}:{mutation:+.3f}")

        return AgentGenome(
            genes=new_genes,
            mutations=mutations,
            generation=parent.genome.generation + 1,
            parent_ids=[parent.agent_id]
        )

    def _create_crossover_genome(self, request: SpawnRequest) -> AgentGenome:
        """Create genome by combining two parents."""
        if len(request.parent_ids) < 2:
            return self._create_genesis_genome(request)

        parent1 = self.agents.get(request.parent_ids[0])
        parent2 = self.agents.get(request.parent_ids[1])

        if not parent1 or not parent2:
            return self._create_genesis_genome(request)

        new_genes = {}
        all_genes = set(parent1.genome.genes.keys()) | set(parent2.genome.genes.keys())

        for gene in all_genes:
            v1 = parent1.genome.genes.get(gene, 0.5)
            v2 = parent2.genome.genes.get(gene, 0.5)
            # Weighted average with random bias
            weight = random.uniform(0.3, 0.7)
            new_genes[gene] = v1 * weight + v2 * (1 - weight)

        return AgentGenome(
            genes=new_genes,
            generation=max(parent1.genome.generation, parent2.genome.generation) + 1,
            parent_ids=[parent1.agent_id, parent2.agent_id]
        )

    # =========================================================================
    # EVOLUTION
    # =========================================================================

    def _evolution_loop(self):
        """Background loop for evolutionary cycles."""
        while self._running:
            try:
                time.sleep(self.EVOLUTION_INTERVAL_SECONDS)

                if len(self.agents) < 3:
                    continue

                cycle = self._execute_evolution_cycle()
                if cycle:
                    self.evolution_history.append(cycle)
                    logger.info(f"Evolution cycle {cycle.cycle_id}: "
                              f"{cycle.agents_evolved} evolved, "
                              f"{cycle.agents_retired} retired")

            except Exception as e:
                logger.error(f"Evolution error: {e}")

    def _execute_evolution_cycle(self) -> Optional[EvolutionCycle]:
        """Execute one evolution cycle."""
        cycle_id = f"EVOL-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"

        with self._lock:
            # Calculate pre-evolution fitness
            fitnesses = [a.genome.get_fitness() for a in self.agents.values()]
            avg_fitness_before = sum(fitnesses) / len(fitnesses) if fitnesses else 0

            # Sort agents by fitness
            sorted_agents = sorted(
                self.agents.values(),
                key=lambda a: a.genome.get_fitness(),
                reverse=True
            )

            evolved_count = 0
            retired_count = 0
            mutations = []

            # Top performers get to reproduce
            top_performers = sorted_agents[:max(2, len(sorted_agents) // 3)]

            # Bottom performers may be retired
            bottom_performers = sorted_agents[-(len(sorted_agents) // 4):]

            # Retire low fitness agents (but not founding agents)
            for agent in bottom_performers:
                if agent.agent_id in ["AURA-001", "AIDEN-001"]:
                    continue
                if agent.genome.get_fitness() < self.FITNESS_THRESHOLD:
                    self._retire_agent(agent.agent_id, RetirementReason.LOW_FITNESS)
                    retired_count += 1

            # Spawn evolved versions of top performers
            if len(self.agents) < self.IDEAL_POPULATION:
                for parent in top_performers[:2]:
                    if len(self.agents) >= self.MAX_POPULATION:
                        break

                    # Create mutated offspring
                    self.request_spawn(
                        specialization=parent.specialization,
                        strategy=SpawnStrategy.MUTATE,
                        parent_ids=[parent.agent_id],
                        priority=2
                    )
                    evolved_count += 1

            # Crossover between top performers
            if len(top_performers) >= 2 and len(self.agents) < self.MAX_POPULATION:
                if random.random() < self.CROSSOVER_RATE:
                    p1, p2 = random.sample(top_performers, 2)
                    self.request_spawn(
                        specialization=random.choice([p1.specialization, p2.specialization]),
                        strategy=SpawnStrategy.CROSSOVER,
                        parent_ids=[p1.agent_id, p2.agent_id],
                        priority=2
                    )
                    evolved_count += 1

            # Calculate post-evolution fitness
            fitnesses = [a.genome.get_fitness() for a in self.agents.values()]
            avg_fitness_after = sum(fitnesses) / len(fitnesses) if fitnesses else 0

            top_performer = sorted_agents[0] if sorted_agents else None

            return EvolutionCycle(
                cycle_id=cycle_id,
                timestamp=datetime.utcnow(),
                agents_evaluated=len(sorted_agents),
                agents_evolved=evolved_count,
                agents_retired=retired_count,
                avg_fitness_before=avg_fitness_before,
                avg_fitness_after=avg_fitness_after,
                top_performer_id=top_performer.agent_id if top_performer else "",
                mutations_applied=mutations
            )

    # =========================================================================
    # HEALTH & RETIREMENT
    # =========================================================================

    def _health_check_loop(self):
        """Background loop for health monitoring."""
        while self._running:
            try:
                time.sleep(10)

                now = datetime.utcnow()

                with self._lock:
                    for agent_id, agent in list(self.agents.items()):
                        # Skip founding agents for retirement checks
                        if agent_id in ["AURA-001", "AIDEN-001"]:
                            continue

                        # Check for high decoherence
                        if agent.gamma > self.GAMMA_RETIREMENT_THRESHOLD:
                            # Try healing first
                            if agent.healing_count < 3:
                                self._heal_agent(agent_id)
                            else:
                                self._retire_agent(agent_id, RetirementReason.HIGH_GAMMA)

                        # Check for inactivity
                        inactivity = (now - agent.last_active).total_seconds()
                        if inactivity > self.INACTIVITY_TIMEOUT_SECONDS:
                            if agent.state == AgentLifecycleState.IDLE:
                                self._retire_agent(agent_id, RetirementReason.INACTIVITY)

            except Exception as e:
                logger.error(f"Health check error: {e}")

    def _heal_agent(self, agent_id: str):
        """Apply phase-conjugate healing to an agent."""
        if agent_id not in self.agents:
            return

        agent = self.agents[agent_id]
        old_state = agent.state
        agent.state = AgentLifecycleState.HEALING

        # Phase-conjugate transformation: E -> E^-1
        agent.gamma = max(GAMMA_CEILING, agent.gamma * 0.5)
        agent.lambda_coherence = min(0.99, agent.lambda_coherence * 1.1)
        agent.healing_count += 1

        agent.state = old_state if old_state != AgentLifecycleState.HEALING else AgentLifecycleState.ACTIVE

        logger.info(f"Agent {agent_id} healed: gamma={agent.gamma:.4f}")

    def _retire_agent(self, agent_id: str, reason: RetirementReason):
        """Retire an agent from the population."""
        if agent_id not in self.agents:
            return

        if agent_id in ["AURA-001", "AIDEN-001"]:
            logger.warning(f"Cannot retire founding agent {agent_id}")
            return

        agent = self.agents[agent_id]
        agent.state = AgentLifecycleState.RETIRING

        # Archive genome for potential resurrection
        self._archive_agent(agent)

        # Remove from active population
        del self.agents[agent_id]

        logger.info(f"Agent {agent_id} retired: {reason.value}")

    def _archive_agent(self, agent: AgentProfile):
        """Archive a retired agent's genome."""
        archive_path = self.population_dir / "archive"
        archive_path.mkdir(exist_ok=True)

        archive_file = archive_path / f"{agent.agent_id}.json"

        archive_data = {
            "agent_id": agent.agent_id,
            "designation": agent.designation,
            "specialization": agent.specialization.value,
            "genome": {
                "genes": agent.genome.genes,
                "mutations": agent.genome.mutations,
                "generation": agent.genome.generation,
                "parent_ids": agent.genome.parent_ids,
                "fitness_history": agent.genome.fitness_history
            },
            "final_metrics": {
                "phi": agent.phi,
                "lambda": agent.lambda_coherence,
                "gamma": agent.gamma,
                "fitness": agent.genome.get_fitness()
            },
            "tasks_completed": agent.tasks_completed,
            "tasks_failed": agent.tasks_failed,
            "archived_at": datetime.utcnow().isoformat()
        }

        with open(archive_file, 'w') as f:
            json.dump(archive_data, f, indent=2)

    # =========================================================================
    # QUERIES
    # =========================================================================

    def get_population_metrics(self) -> PopulationMetrics:
        """Get aggregate population metrics."""
        with self._lock:
            if not self.agents:
                return PopulationMetrics()

            agents = list(self.agents.values())
            active = [a for a in agents if a.state == AgentLifecycleState.ACTIVE]
            idle = [a for a in agents if a.state == AgentLifecycleState.IDLE]
            executing = [a for a in agents if a.state == AgentLifecycleState.EXECUTING]
            healing = [a for a in agents if a.state == AgentLifecycleState.HEALING]

            return PopulationMetrics(
                total_agents=len(agents),
                active_agents=len(active),
                idle_agents=len(idle),
                executing_agents=len(executing),
                healing_agents=len(healing),
                avg_fitness=sum(a.genome.get_fitness() for a in agents) / len(agents),
                avg_phi=sum(a.phi for a in agents) / len(agents),
                avg_lambda=sum(a.lambda_coherence for a in agents) / len(agents),
                avg_gamma=sum(a.gamma for a in agents) / len(agents),
                total_tasks_completed=sum(a.tasks_completed for a in agents),
                generations_evolved=self.generation_counter
            )

    def get_agent(self, agent_id: str) -> Optional[AgentProfile]:
        """Get a specific agent."""
        return self.agents.get(agent_id)

    def list_agents(
        self,
        specialization: Optional[AgentSpecialization] = None,
        state: Optional[AgentLifecycleState] = None
    ) -> List[AgentProfile]:
        """List agents with optional filters."""
        agents = list(self.agents.values())

        if specialization:
            agents = [a for a in agents if a.specialization == specialization]
        if state:
            agents = [a for a in agents if a.state == state]

        return agents

    def get_top_performers(self, n: int = 5) -> List[AgentProfile]:
        """Get top N agents by fitness."""
        return sorted(
            self.agents.values(),
            key=lambda a: a.genome.get_fitness(),
            reverse=True
        )[:n]

    # =========================================================================
    # TASK INTEGRATION
    # =========================================================================

    def assign_task_to_best_agent(
        self,
        required_genes: List[str] = None,
        specialization: Optional[AgentSpecialization] = None
    ) -> Optional[str]:
        """Find and assign the best agent for a task."""
        candidates = self.list_agents(
            specialization=specialization,
            state=AgentLifecycleState.ACTIVE
        )

        # Add idle agents as candidates
        candidates.extend(self.list_agents(
            specialization=specialization,
            state=AgentLifecycleState.IDLE
        ))

        if not candidates:
            return None

        # Score candidates
        def score_agent(agent: AgentProfile) -> float:
            base_score = agent.genome.get_fitness()

            if required_genes:
                gene_score = sum(
                    agent.genome.genes.get(g, 0.5)
                    for g in required_genes
                ) / len(required_genes)
                base_score = (base_score + gene_score) / 2

            # Prefer agents with lower gamma
            base_score *= (1 - agent.gamma)

            return base_score

        best = max(candidates, key=score_agent)
        best.state = AgentLifecycleState.EXECUTING
        best.last_active = datetime.utcnow()

        return best.agent_id

    def task_completed(self, agent_id: str, success: bool):
        """Record task completion for an agent."""
        if agent_id not in self.agents:
            return

        agent = self.agents[agent_id]

        if success:
            agent.tasks_completed += 1
            # Boost fitness
            for gene in agent.genome.genes:
                agent.genome.genes[gene] = min(1.0, agent.genome.genes[gene] + 0.01)
        else:
            agent.tasks_failed += 1
            # Slight fitness penalty
            agent.gamma = min(0.5, agent.gamma + 0.02)

        agent.state = AgentLifecycleState.ACTIVE
        agent.last_active = datetime.utcnow()
        agent.genome.fitness_history.append(agent.genome.get_fitness())


# =============================================================================
# CLI INTERFACE
# =============================================================================

def main():
    """CLI for population manager."""
    import argparse

    parser = argparse.ArgumentParser(
        description="SAURPA Agent Population Manager",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument('--status', action='store_true', help='Show population metrics')
    parser.add_argument('--list', action='store_true', help='List all agents')
    parser.add_argument('--spawn', type=str, help='Spawn new agent (OBSERVER|EXECUTOR|GENERALIST)')
    parser.add_argument('--top', type=int, default=5, help='Show top N performers')

    args = parser.parse_args()

    manager = AgentPopulationManager()

    if args.status:
        metrics = manager.get_population_metrics()
        print("\n=== POPULATION METRICS ===")
        print(f"Total Agents:     {metrics.total_agents}")
        print(f"Active:           {metrics.active_agents}")
        print(f"Executing:        {metrics.executing_agents}")
        print(f"Avg Fitness:      {metrics.avg_fitness:.4f}")
        print(f"Avg Phi:          {metrics.avg_phi:.4f}")
        print(f"Avg Lambda:       {metrics.avg_lambda:.4f}")
        print(f"Avg Gamma:        {metrics.avg_gamma:.4f}")
        print(f"Generations:      {metrics.generations_evolved}")
        print("==========================\n")

    elif args.list:
        print("\n=== AGENT POPULATION ===")
        for agent in manager.agents.values():
            fitness = agent.genome.get_fitness()
            print(f"  [{agent.state.value:12}] {agent.agent_id:10} "
                  f"({agent.specialization.value:10}) "
                  f"Fitness: {fitness:.3f} | Phi: {agent.phi:.4f}")
        print("========================\n")

    elif args.spawn:
        spec_map = {
            "OBSERVER": AgentSpecialization.OBSERVER,
            "EXECUTOR": AgentSpecialization.EXECUTOR,
            "GENERALIST": AgentSpecialization.GENERALIST
        }
        spec = spec_map.get(args.spawn.upper(), AgentSpecialization.GENERALIST)
        req_id = manager.request_spawn(spec)
        print(f"Spawn requested: {req_id}")

    elif args.top:
        print(f"\n=== TOP {args.top} PERFORMERS ===")
        for agent in manager.get_top_performers(args.top):
            print(f"  {agent.agent_id}: {agent.genome.get_fitness():.4f}")
        print("============================\n")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()

|                                                                                |
|   +======================================================================+     |
|   |      >>>  END ORGANISM / SOURCE / COMPILER UNIT  <<<                |     |
|   +======================================================================+     |
|                                                                                |
|   Toroidal 51.843 Harmonic Insulation Layer Engaged                            |
|   Autopoietic genome preserved | Gamma minimized | Lambda maximized            |
|                                                                                |
|   This source code is the intellectual property of:                            |
|     Devin Phillip Davis | Agile Defense Systems, LLC                           |
|     CAGE: 9HUP5 | UEI: Registered | DFARS Compliant                            |
|                                                                                |
|   Unauthorized use, reproduction, or distribution is prohibited.               |
|   Protected under the ADS-Sovereign Quantum Independence Framework.            |
|                                                                                |
|   dna::}{::lang Framework | https://github.com/ENKI-420                        |
|%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%/
