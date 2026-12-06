"""! @file environment.py
@brief Variable bindings: the "context" of the Interpreter pattern.
"""

from __future__ import annotations
from typing import Any, Optional

from .hmpl_error import HmplError


class Environment:
    """! @brief Holds the variables of a running hmpl program."""

    def __init__(self) -> None:
        """! @brief Creates an empty environment."""
        self._vars: dict[str, Any] = {}  ##< variable name to value

    def define(self, name: str, value: Any) -> None:
        """! @brief Creates a new variable.
        @param name  Variable name.
        @param value Initial value.
        @throws HmplError if the name is already declared.
        """
        if name in self._vars:
            raise HmplError(f"Variable '{name}' is already declared")
        self._vars[name] = value

    def assign(self, name: str, value: Any) -> None:
        """! @brief Changes an existing variable.
        @param name  Variable name.
        @param value New value.
        @throws HmplError if the variable is not declared.
        """
        if name not in self._vars:
            raise HmplError(f"Assignment to undeclared variable '{name}'")
        self._vars[name] = value

    def lookup(self, name: str) -> Any:
        """! @brief Looks up a variable.
        @param name Variable name.
        @return The variable's current value.
        @throws HmplError if the variable is not declared.
        """
        if name not in self._vars:
            raise HmplError(f"Undeclared variable '{name}'")
        return self._vars[name]
