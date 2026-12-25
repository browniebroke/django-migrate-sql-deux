from collections import defaultdict
from importlib import import_module

from django.apps import apps
from django.conf import settings
from django.db.migrations.exceptions import CircularDependencyError, NodeNotFoundError
from django.db.migrations.graph import Node

SQL_CONFIG_MODULE = settings.__dict__.get("SQL_CONFIG_MODULE", "sql_config")


class SQLStateGraph:
    """
    Represents graph assembled by SQL items as nodes and parent-child relations as arcs.
    """

    def __init__(self):
        self.nodes = {}
        self.node_map = {}
        self.dependencies = defaultdict(set)

    def remove_node(self, key):
        # XXX: Workaround for Issue #2
        # Silences state aggregation problem in `migrate` command.
        if key in self.nodes and key in self.node_map:
            del self.nodes[key]
            del self.node_map[key]

    def add_node(self, key, sql_item):
        node = Node(key)
        self.node_map[key] = node
        self.nodes[key] = sql_item

    def add_lazy_dependency(self, child, parent):
        """
        Add dependency to be resolved and applied later.
        """
        self.dependencies[child].add(parent)

    def remove_lazy_dependency(self, child, parent):
        """
        Add dependency to be resolved and applied later.
        """
        self.dependencies[child].remove(parent)

    def remove_lazy_for_child(self, child):
        """
        Remove dependency to be resolved and applied later.
        """
        if child in self.dependencies:
            del self.dependencies[child]

    def build_graph(self):
        """
        Read lazy dependency list and build graph.
        """
        for child, parents in self.dependencies.items():
            if child not in self.nodes:
                raise NodeNotFoundError(
                    f"App {child[0]} SQL item dependencies reference nonexistent child node {child!r}",
                    child,
                )
            for parent in parents:
                if parent not in self.nodes:
                    raise NodeNotFoundError(
                        f"App {child[0]} SQL item dependencies reference nonexistent parent node {parent!r}",
                        parent,
                    )
                self.node_map[child].add_parent(self.node_map[parent])
                self.node_map[parent].add_child(self.node_map[child])

        for node in self.nodes:
            self.ensure_not_cyclic(node, lambda x: (parent.key for parent in self.node_map[x].parents))

    def ensure_not_cyclic(self, start, get_children):
        # Algo from GvR:
        # http://neopythonic.blogspot.co.uk/2009/01/detecting-cycles-in-directed-graph.html
        todo = set(self.nodes)
        while todo:
            node = todo.pop()
            stack = [node]
            while stack:
                top = stack[-1]
                for node in get_children(top):
                    if node in stack:
                        cycle = stack[stack.index(node) :]
                        raise CircularDependencyError(", ".join("{}.{}".format(*n) for n in cycle))
                    if node in todo:
                        stack.append(node)
                        todo.remove(node)
                        break
                else:
                    node = stack.pop()


def build_current_graph():
    """
    Read current state of SQL items from the current project state.

    Returns:
        (SQLStateGraph) Current project state graph.

    """
    graph = SQLStateGraph()
    for app_name, config in apps.app_configs.items():
        module_name = f"{config.module.__name__}.{SQL_CONFIG_MODULE}"  # ty: ignore[missing-union-attribute]
        try:
            module = import_module(module_name)
        except ModuleNotFoundError as exc:
            if exc.name != module_name:
                raise
            continue
        for sql_item in getattr(module, "sql_items", ()):
            graph.add_node((app_name, sql_item.name), sql_item)

            for dep in sql_item.dependencies:
                graph.add_lazy_dependency((app_name, sql_item.name), dep)

    graph.build_graph()
    return graph
