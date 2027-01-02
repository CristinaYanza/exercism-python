"""Implement a basic reactive spreadsheet system."""


def propagate_changes(input_cell):
    """Update dependent cells and notify callbacks after stabilization."""
    affected_cells = set()

    def collect_cells(cell):
        for dependent in cell.dependents:
            if dependent not in affected_cells:
                affected_cells.add(dependent)
                collect_cells(dependent)

    collect_cells(input_cell)

    updated_cells = []

    def update_cell(cell):
        for dependency in cell.inputs:
            if dependency in affected_cells:
                update_cell(dependency)

        if cell not in updated_cells:
            new_value = cell.compute_function(
                [dependency.value for dependency in cell.inputs]
            )

            if cell.value != new_value:
                cell.value = new_value
                updated_cells.append(cell)

    for cell in affected_cells:
        update_cell(cell)

    for cell in updated_cells:
        for callback in cell.callbacks:
            callback(cell.value)


class InputCell:  # pylint: disable=too-few-public-methods
    """Represent a cell whose value can be changed."""

    def __init__(self, initial_value):
        """Initialize the input cell."""
        self._value = initial_value
        self.dependents = []

    @property
    def value(self):
        """Return the current value."""
        return self._value

    @value.setter
    def value(self, new_value):
        """Change the value and update dependent cells."""
        if self._value != new_value:
            self._value = new_value
            propagate_changes(self)


class ComputeCell:
    """Represent a cell calculated from other cells."""

    def __init__(self, inputs, compute_function):
        """Initialize the compute cell."""
        self.inputs = inputs
        self.compute_function = compute_function
        self.callbacks = []
        self.dependents = []

        self.value = compute_function(
            [cell.value for cell in inputs]
        )

        for cell in inputs:
            cell.dependents.append(self)

    def add_callback(self, callback):
        """Register a callback."""
        if callback not in self.callbacks:
            self.callbacks.append(callback)

    def remove_callback(self, callback):
        """Remove a registered callback."""
        if callback in self.callbacks:
            self.callbacks.remove(callback)
