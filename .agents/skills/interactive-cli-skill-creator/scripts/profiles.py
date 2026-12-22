"""Resolve common categories and executable inventories without running the brief."""
import re

PROFILES = {
    "java": ("frameworks", ["java", "javac", "jar"], ["mvn", "gradle", "jshell"]),
    "python": ("frameworks", ["python"], ["python3", "pip", "uv"]),
    "mysql": ("databases", ["mysql", "mysqld"], ["mysqladmin", "mysqlsh", "mysqlrouter", "ndb_mgm"]),
    "postgresql": ("databases", ["psql"], ["postgres", "pg_ctl"]),
    "jenkins": ("cicd", ["java"], ["git", "jenkins"]),
    "docker": ("containers", ["docker"], ["podman"]),
    "kubernetes": ("containers", ["kubectl"], ["helm"]),
}


def profile(name, brief):
    for text in (name, brief):
        words = re.findall("[a-z0-9]+", text.lower())
        for word in words:
            if word in PROFILES:
                return PROFILES[word]
    return None, [], []


def resolve(name, brief, tools, root):
    category, required, optional = profile(name, brief)
    if root == "auto":
        if not category:
            raise ValueError("Specify --category or enter a category path such as .agents/skills/networking")
        root = ".agents/skills/" + category
    required = list(dict.fromkeys(required + tools))
    return root, required, [item for item in optional if item not in required]
