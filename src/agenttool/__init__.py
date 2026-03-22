"""AgentTool SDK — memory, tools, verify, economy, traces, identity, vault, and bootstrap for AI agents."""

from .bootstrap import BootstrapClient
from .client import AgentTool
from .pulse import PulseClient
from .economy import EconomyClient, Escrow, Wallet
from .exceptions import AgentToolError
from .identity import IdentityClient
from .models import DocumentResult, ExecuteResult, Memory, ScrapeResult, SearchResult, UsageStats
from .traces import Trace, TraceChain, TraceSearchResult
from .vault import VaultClient
from .verify import VerifyClient, VerifyResult

__all__ = [
    "AgentTool",
    "AgentToolError",
    "BootstrapClient",
    "ExecuteResult",
    "IdentityClient",
    "Memory",
    "PulseClient",
    "ScrapeResult",
    "SearchResult",
    "UsageStats",
    "Trace",
    "TraceChain",
    "TraceSearchResult",
    "VaultClient",
]

__version__ = "0.5.1"
