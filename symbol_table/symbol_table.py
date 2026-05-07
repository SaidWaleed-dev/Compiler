class SymbolTable:
    """
    Symbol Table keeps track of variable names and their types within a specific scope.
    """
    def __init__(self, parent=None):
        self.symbols = {}
        self.parent = parent

    def declare(self, name, var_type):
        """Declare a new variable in the current scope. Returns False if already declared."""
        if name in self.symbols:
            return False
        self.symbols[name] = var_type
        return True

    def lookup(self, name):
        """Look up a variable by name. Checks current scope, then parent scopes."""
        if name in self.symbols:
            return self.symbols[name]
        if self.parent is not None:
            return self.parent.lookup(name)
        return None

    def __str__(self):
        return f"Symbols: {self.symbols}"
