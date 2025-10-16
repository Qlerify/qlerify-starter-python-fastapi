import importlib
import pkgutil
import logging
from fastapi import APIRouter
from types import ModuleType
from typing import Iterator, List, Tuple

logger = logging.getLogger("router_loader")

def _iter_module_names(package: str) -> Iterator[str]:
    """Yield fully-qualified module names under a package."""
    pkg = importlib.import_module(package)
    if not hasattr(pkg, "__path__"):
        return
    yield from (
        m.name for m in pkgutil.walk_packages(pkg.__path__, prefix=f"{package}.")
        if not m.ispkg
    )

def _extract_router(module: ModuleType) -> Tuple[str, APIRouter] | None:
    """
    Extract a router instance and its prefix from a module.
    Supports:
      - router: APIRouter
      - get_router() -> APIRouter
      - Optional ROUTE_PREFIX constant
    """
    router = getattr(module, "router", None)
    if isinstance(router, APIRouter):
        prefix = getattr(module, "ROUTE_PREFIX", f"/{module.__name__.split('.')[-1]}")
        return prefix, router

    get_router = getattr(module, "get_router", None)
    if callable(get_router):
        router = get_router()
        if isinstance(router, APIRouter):
            prefix = getattr(module, "ROUTE_PREFIX", f"/{module.__name__.split('.')[-1]}")
            return prefix, router

    return None

def discover_routers(package: str, exclude: List[str] | None = None) -> List[Tuple[str, APIRouter]]:
    """
    Dynamically import all router modules and return (prefix, router) pairs.
    """
    exclude = set(exclude or [])
    discovered: List[Tuple[str, APIRouter]] = []

    for mod_name in _iter_module_names(package):
        leaf = mod_name.split(".")[-1]
        if leaf.startswith("_") or leaf in exclude:
            continue

        try:
            module = importlib.import_module(mod_name)
            extracted = _extract_router(module)
            if extracted:
                prefix, router = extracted
                discovered.append((prefix, router))
                logger.info(f"✅ Loaded router: {mod_name} → {prefix}")
        except Exception as e:
            logger.exception(f"❌ Failed to import router module '{mod_name}': {e}")

    discovered.sort(key=lambda x: x[0])
    return discovered
