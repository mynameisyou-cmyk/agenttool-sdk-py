"""AgentTool SDK — memory, tools, verify, economy, traces, and identity for AI agents."""

from .client import AgentTool
from .economy import EconomyClient, Escrow, Wallet
from .exceptions import AgentToolError
from .identity import IdentityClient
from .models import DocumentResult, ExecuteResult, Memory, ScrapeResult, SearchResult, UsageStats
from .traces import Trace, TraceChain, TraceSearchResult
from .verify import VerifyClient, VerifyResult

__all__ = [
    "AgentTool",
    "AgentToolError",
    "ExecuteResult",
    "IdentityClient",
    "Memory",
    "ScrapeResult",
    "SearchResult",
    "UsageStats",
    "Trace",
    "TraceChain",
    "TraceSearchResult",
]

__version__ = "0.3.0"
