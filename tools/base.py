from abc import ABC, abstractmethod
from typing import Dict, Any
import json
import os


class BaseTool(ABC):
    """Base class for all tools"""

    name: str = None

    @abstractmethod
    def execute(self, **kwargs) -> Dict[str, Any]:
        """Execute the tool with given parameters"""
        pass

    @classmethod
    def get_schema(cls) -> Dict[str, Any]:
        """Load and return the JSON schema for this tool"""
        tool_dir = os.path.dirname(
            os.path.abspath(cls.__module__.replace(".", "/") + ".py")
        )
        schema_path = os.path.join(tool_dir, "schema.json")

        with open(schema_path, "r") as f:
            return json.load(f)

    def _success_response(self, result: Any) -> Dict[str, Any]:
        """Standard success response format"""
        return {"status": "success", "content": [{"text": str(result)}]}

    def _error_response(self, error: str) -> Dict[str, Any]:
        """Standard error response format"""
        return {"status": "error", "content": [{"text": f"Error: {error}"}]}
