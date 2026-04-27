# Network Model
"""
Module for representing and managing network topology using NetworkX.
Provides functionality to create, query, and analyze network graphs.
"""
import networkx as nx
from typing import Dict, List, Any
from backend.config.settings import NETWORK_NODES, NETWORK_CONNECTIONS


def create_network() -> nx.DiGraph:
    """
    Create a directed graph representing the network topology.

    Returns:
        nx.DiGraph: Network graph with nodes and edges
    """
    graph = nx.DiGraph()

    # Add nodes with attributes
    for node in NETWORK_NODES:
        graph.add_node(node, type=get_node_type(node))

    # Add edges representing connections
    graph.add_edges_from(NETWORK_CONNECTIONS)

    return graph


def get_node_type(node: str) -> str:
    """
    Determine the type of a network node based on its name.

    Args:
        node: Node name

    Returns:
        str: Node type (e.g., 'external', 'security', 'server')
    """
    node_types = {
        "Internet": "external",
        "Firewall": "security",
        "Web Server": "server",
        "API Server": "server",
        "Database": "storage"
    }
    return node_types.get(node, "unknown")


def get_network_data() -> Dict[str, Any]:
    """
    Get network topology data including nodes and edges.

    Returns:
        Dict containing nodes and connections
    """
    graph = create_network()

    nodes = []
    for node, attrs in graph.nodes(data=True):
        nodes.append({
            "id": node,
            "type": attrs.get("type", "unknown")
        })

    return {
        "nodes": nodes,
        "connections": list(graph.edges)
    }


def get_shortest_path(start: str, end: str) -> List[str]:
    """
    Find the shortest path between two nodes in the network.

    Args:
        start: Starting node
        end: Ending node

    Returns:
        List of nodes in the shortest path
    """
    graph = create_network()
    try:
        return nx.shortest_path(graph, start, end)
    except nx.NetworkXNoPath:
        return []


def get_all_paths(start: str, end: str) -> List[List[str]]:
    """
    Get all possible paths between two nodes.

    Args:
        start: Starting node
        end: Ending node

    Returns:
        List of all paths
    """
    graph = create_network()
    try:
        return list(nx.all_simple_paths(graph, start, end))
    except nx.NetworkXNoPath:
        return []