"""
Agent workflows for Ollama-based autonomous agents
"""
import logging
from typing import List, Dict, Any, Callable
from enum import Enum
import json

logger = logging.getLogger(__name__)

class AgentAction(Enum):
    """Enum for agent actions"""
    THINK = "think"
    ACT = "act"
    OBSERVE = "observe"
    CONCLUDE = "conclude"

class AgentMemory:
    """Memory management for agents"""
    
    def __init__(self, max_history: int = 10):
        """
        Initialize agent memory
        
        Args:
            max_history: Maximum number of interactions to store
        """
        self.max_history = max_history
        self.history: List[Dict[str, Any]] = []
        self.observations: List[str] = []
        self.thoughts: List[str] = []
    
    def add_interaction(self, role: str, content: str):
        """Add interaction to history"""
        self.history.append({
            "role": role,
            "content": content
        })
        
        if len(self.history) > self.max_history:
            self.history.pop(0)
    
    def add_observation(self, observation: str):
        """Add observation"""
        self.observations.append(observation)
    
    def add_thought(self, thought: str):
        """Add thought"""
        self.thoughts.append(thought)
    
    def get_context(self) -> str:
        """Get formatted context from memory"""
        context = "Previous interactions:\n"
        for item in self.history:
            context += f"{item['role']}: {item['content']}\n"
        return context
    
    def clear(self):
        """Clear memory"""
        self.history = []
        self.observations = []
        self.thoughts = []

class Agent:
    """Base agent class for autonomous workflows"""
    
    def __init__(self, name: str, model: str = "llama2"):
        """
        Initialize agent
        
        Args:
            name: Agent name
            model: LLM model to use
        """
        self.name = name
        self.model = model
        self.memory = AgentMemory()
        self.tools: Dict[str, Callable] = {}
        self.max_iterations = 10
    
    def register_tool(self, name: str, func: Callable):
        """
        Register a tool for the agent to use
        
        Args:
            name: Tool name
            func: Callable function
        """
        self.tools[name] = func
        logger.info(f"Tool '{name}' registered for agent '{self.name}'")
    
    def think(self, prompt: str) -> str:
        """
        Agent thinking step
        
        Args:
            prompt: Thinking prompt
        
        Returns:
            Thought output
        """
        thought = f"Analyzing: {prompt}"
        self.memory.add_thought(thought)
        return thought
    
    def act(self, action: str, tool_name: str, tool_input: str) -> str:
        """
        Agent action step
        
        Args:
            action: Action description
            tool_name: Name of tool to use
            tool_input: Input for tool
        
        Returns:
            Action result
        """
        if tool_name not in self.tools:
            return f"Error: Tool '{tool_name}' not found"
        
        try:
            result = self.tools[tool_name](tool_input)
            self.memory.add_observation(result)
            return result
        
        except Exception as e:
            logger.error(f"Error executing tool '{tool_name}': {str(e)}")
            return f"Error: {str(e)}"
    
    def reason(self, observations: List[str]) -> str:
        """
        Reason over observations
        
        Args:
            observations: List of observations
        
        Returns:
            Reasoning output
        """
        reasoning = f"Based on observations: {len(observations)} facts gathered"
        self.memory.add_thought(reasoning)
        return reasoning
    
    def run(self, task: str) -> Dict[str, Any]:
        """
        Run agent on a task
        
        Args:
            task: Task to complete
        
        Returns:
            Task result
        """
        logger.info(f"Agent '{self.name}' starting task: {task}")
        self.memory.add_interaction("user", task)
        
        iteration = 0
        result = None
        
        while iteration < self.max_iterations:
            iteration += 1
            
            # Thinking phase
            thought = self.think(f"Iteration {iteration}: {task}")
            
            # Acting phase (if needed)
            if self.tools:
                tool_name = list(self.tools.keys())[0]
                action_result = self.act("use_tool", tool_name, task)
            
            # Check if done
            if iteration >= 2:
                result = {
                    "task": task,
                    "iterations": iteration,
                    "status": "completed",
                    "thoughts": self.memory.thoughts,
                    "observations": self.memory.observations
                }
                break
        
        return result

class MultiAgentSystem:
    """Multi-agent system for collaborative workflows"""
    
    def __init__(self):
        """Initialize multi-agent system"""
        self.agents: Dict[str, Agent] = {}
        self.shared_memory = AgentMemory()
    
    def add_agent(self, agent: Agent):
        """
        Add agent to system
        
        Args:
            agent: Agent instance
        """
        self.agents[agent.name] = agent
        logger.info(f"Agent '{agent.name}' added to system")
    
    def coordinate_agents(self, task: str) -> Dict[str, Any]:
        """
        Coordinate multiple agents on a task
        
        Args:
            task: Task to complete
        
        Returns:
            Coordination results
        """
        results = {}
        
        for agent_name, agent in self.agents.items():
            logger.info(f"Dispatching task to agent: {agent_name}")
            result = agent.run(task)
            results[agent_name] = result
        
        return {
            "task": task,
            "agent_results": results,
            "num_agents": len(self.agents)
        }

# Example workflow
class ResearchAgent(Agent):
    """Agent specialized in research tasks"""
    
    def __init__(self, name: str = "researcher"):
        super().__init__(name)
        self.research_log = []
    
    def research(self, topic: str) -> str:
        """
        Conduct research on a topic
        
        Args:
            topic: Research topic
        
        Returns:
            Research findings
        """
        findings = f"Research findings on {topic}"
        self.research_log.append(findings)
        return findings
    
    def synthesize_findings(self) -> str:
        """Synthesize research findings"""
        return f"Synthesis from {len(self.research_log)} research items"

# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    # Create agents
    agent1 = Agent("assistant1")
    agent2 = ResearchAgent("researcher1")
    
    # Register tools
    agent1.register_tool("search", lambda x: f"Search results for: {x}")
    agent2.register_tool("analyze", lambda x: f"Analysis of: {x}")
    
    # Create multi-agent system
    system = MultiAgentSystem()
    system.add_agent(agent1)
    system.add_agent(agent2)
    
    # Coordinate on task
    results = system.coordinate_agents("Research machine learning applications")
    print(json.dumps(results, indent=2, default=str))
