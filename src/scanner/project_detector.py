"""Project type detection based on file patterns and dependencies."""

from pathlib import Path
from typing import Dict, List, Optional
from enum import Enum


class ProjectType(Enum):
    BACKEND_PYTHON = "backend_python"
    BACKEND_JAVA = "backend_java"
    FRONTEND_REACT = "frontend_react"
    MOBILE_ANDROID = "mobile_android"
    UNKNOWN = "unknown"


class ProjectDetector:
    """Detects project type based on file patterns and dependencies."""
    
    DETECTION_PATTERNS = {
        ProjectType.BACKEND_PYTHON: {
            'files': ['requirements.txt', 'setup.py', 'pyproject.toml', 'Pipfile'],
            'directories': ['venv', '.venv', '__pycache__'],
            'extensions': ['.py'],
            'keywords': ['flask', 'django', 'fastapi', 'tornado', 'pyramid']
        },
        ProjectType.BACKEND_JAVA: {
            'files': ['pom.xml', 'build.gradle', 'build.xml'],
            'directories': ['src/main/java', 'target', 'build'],
            'extensions': ['.java', '.class', '.jar'],
            'keywords': ['spring', 'jakarta', 'struts', 'hibernate']
        },
        ProjectType.FRONTEND_REACT: {
            'files': ['package.json', 'yarn.lock', 'package-lock.json'],
            'directories': ['node_modules', 'build', 'dist', 'src'],
            'extensions': ['.js', '.jsx', '.ts', '.tsx'],
            'keywords': ['react', 'next', 'gatsby', 'create-react-app']
        },
        ProjectType.MOBILE_ANDROID: {
            'files': ['AndroidManifest.xml', 'build.gradle', 'gradle.properties'],
            'directories': ['app/src/main', 'res', 'assets'],
            'extensions': ['.java', '.kt', '.xml'],
            'keywords': ['android', 'androidx', 'kotlin-android']
        }
    }
    
    def detect_project_type(self, source_path: Path) -> ProjectType:
        """Detect project type from source directory."""
        scores = {project_type: 0 for project_type in ProjectType if project_type != ProjectType.UNKNOWN}
        
        # Check files and directories
        for project_type, patterns in self.DETECTION_PATTERNS.items():
            score = 0
            
            # File patterns
            for file_pattern in patterns['files']:
                if self._find_files(source_path, file_pattern):
                    score += 3
            
            # Directory patterns
            for dir_pattern in patterns['directories']:
                if self._find_directories(source_path, dir_pattern):
                    score += 2
            
            # Extension patterns
            for ext in patterns['extensions']:
                if self._count_files_with_extension(source_path, ext) > 0:
                    score += 1
            
            # Keyword patterns in files
            keyword_score = self._check_keywords(source_path, patterns['keywords'])
            score += keyword_score * 2
            
            scores[project_type] = score
        
        # Return highest scoring project type
        max_score = max(scores.values())
        if max_score == 0:
            return ProjectType.UNKNOWN
        
        return max(scores, key=scores.get)
    
    def _find_files(self, path: Path, pattern: str) -> bool:
        """Check if files matching pattern exist."""
        return len(list(path.rglob(pattern))) > 0
    
    def _find_directories(self, path: Path, pattern: str) -> bool:
        """Check if directories matching pattern exist."""
        return any(p.is_dir() and pattern in str(p) for p in path.rglob('*'))
    
    def _count_files_with_extension(self, path: Path, extension: str) -> int:
        """Count files with specific extension."""
        return len(list(path.rglob(f'*{extension}')))
    
    def _check_keywords(self, path: Path, keywords: List[str]) -> int:
        """Check for keywords in configuration files."""
        config_files = ['requirements.txt', 'package.json', 'pom.xml', 'build.gradle']
        keyword_count = 0
        
        for config_file in config_files:
            files = list(path.rglob(config_file))
            for file_path in files:
                try:
                    content = file_path.read_text(encoding='utf-8').lower()
                    keyword_count += sum(1 for keyword in keywords if keyword in content)
                except:
                    continue
        
        return keyword_count