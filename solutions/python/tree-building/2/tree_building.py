"""Module for building a tree from unordered records."""


class Record:
    """Represent a record with an ID and a parent ID."""

    def __init__(self, record_id, parent_id):
        self.record_id = record_id
        self.parent_id = parent_id


class Node:
    """Represent a node in a tree."""

    def __init__(self, node_id):
        self.node_id = node_id
        self.children = []


def BuildTree(records):
    """Build a tree from a list of records."""
    if not records:
        return None

    records.sort(key=lambda record: record.record_id)

    nodes = {}

    for record in records:
        if record.record_id in nodes:
            raise ValueError("Record IDs must be unique.")

        if record.parent_id == record.record_id:
            if record.record_id != 0:
                raise ValueError(
                    "Only root should have equal record and parent id."
                )

        elif record.parent_id > record.record_id:
            raise ValueError(
                "Node parent_id should be smaller than its record_id."
            )

        nodes[record.record_id] = Node(record.record_id)

    if list(nodes) != list(range(len(records))):
        raise ValueError("Record id is invalid or out of order.")

    for record in records:
        if record.record_id != 0:
            nodes[record.parent_id].children.append(
                nodes[record.record_id]
            )

    return nodes[0]