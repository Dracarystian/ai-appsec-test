"""AST parsing utilities for Python source code analysis."""

import ast
from pathlib import Path
from typing import List, Dict, Any


class ASTParser:
    """Parses Python source code using AST."""
    
    def parse_file(self, file_path: Path) -> ast.AST:
        """Parse a Python file and return its AST."""
        with open(file_path, 'r', encoding='utf-8') as f:
            return ast.parse(f.read(), filename=str(file_path))
    
    def extract_functions(self, tree: ast.AST) -> List[Dict[str, Any]]:
        """Extract function definitions from AST."""
        functions = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions.append({
                    'name': node.name,
                    'lineno': node.lineno,
                    'args': [arg.arg for arg in node.args.args]
                })
        return functions