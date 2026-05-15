from .research import ResearchAgent
from .analysis import AnalysisAgent
from .creative import CreativeAgent

AGENTS = {
    "research": ResearchAgent(),
    "analysis": AnalysisAgent(),
    "creative": CreativeAgent(),
}