"""Fail-closed research data-use policy; this is not an OS security sandbox."""
from pathlib import Path
import json

DEFAULT_REGISTRY = Path(__file__).resolve().parent / 'research/data_use_registry.json'

# These records were added by separate, completed scoped studies. Recognizing
# their schema must not authorize them through this development-only reader.
SCOPED_RECORD_PURPOSES = {
    'paired_carry_development': {'fixed_carry_cashflow_screen', 'causal_carry_participation'},
    'saved_development_cashflows': {'causal_carry_participation'},
}


def require_access(path: Path, purpose: str, registry_path: Path = DEFAULT_REGISTRY) -> dict:
    """Authorize a declared development path before a caller reads any content.

    The registry lives in PROJECT/research. Unknown paths/purposes, ambiguous
    aliases and malformed registries are denied. No model or market reader is
    imported. Current policy permits development only; confirmation requires a
    separately reviewed policy change, not a caller flag or a fabricated receipt.
    """
    try:
        registry_path = Path(registry_path).resolve(strict=True)
        root = registry_path.parent.parent
        payload = json.loads(registry_path.read_text(encoding='utf-8'))
        if type(payload.get('version')) is not int or payload['version'] != 1:
            raise ValueError('Unsupported registry version')
        records = payload['records']
        if not isinstance(records, list) or not records:
            raise ValueError('Missing records')
        requested = Path(path)
        requested = (requested if requested.is_absolute() else root / requested).resolve()
        if not requested.is_relative_to(root) or purpose != 'development':
            raise ValueError('Path or purpose outside declared development scope')
        canonical = {}
        for record in records:
            rel = Path(record['path'])
            if rel.is_absolute() or '..' in rel.parts:
                raise ValueError('Registry path is not project-relative')
            resolved = (root / rel).resolve()
            if not resolved.is_relative_to(root) or resolved in canonical:
                raise ValueError('Duplicate or escaped registry path')
            role = record['role']
            scoped = role in SCOPED_RECORD_PURPOSES
            if role not in ('train', 'validation', 'test', 'september') and not scoped:
                raise ValueError('Unknown role')
            if record['status'] not in ('consumed', 'reserved'):
                raise ValueError('Unknown use status')
            purposes = record['permitted_purposes']
            allowed = SCOPED_RECORD_PURPOSES[role] if scoped else {'development'}
            if not isinstance(purposes, list) or any(p not in allowed for p in purposes):
                raise ValueError('Unsupported purpose in registry')
            if 'reservation_owner' not in record or 'release_receipt' not in record:
                raise ValueError('Missing reservation provenance')
            if scoped:
                receipt = record['release_receipt']
                digest = record.get('sha256')
                if (not isinstance(receipt, str) or not receipt
                        or Path(receipt).is_absolute() or '..' in Path(receipt).parts
                        or not (root / receipt).resolve().is_relative_to(root)
                        or not isinstance(digest, str) or len(digest) != 64
                        or any(ch not in '0123456789abcdef' for ch in digest)):
                    raise ValueError('Invalid scoped record provenance')
            if record['status'] == 'reserved' or record['role'] in ('test', 'september'):
                if purposes or not isinstance(record['reservation_owner'], str) or not record['reservation_owner']:
                    raise ValueError('Reserved record must deny access and name owner')
            canonical[resolved] = record
        selected = canonical.get(requested)
        if selected is None or purpose not in selected['permitted_purposes']:
            raise ValueError('Undeclared or reserved dataset')
        # Resolve follows symlinks; samefile additionally catches hardlink aliases.
        for candidate, record in canonical.items():
            if purpose not in record['permitted_purposes'] and candidate.exists() and requested.exists():
                if requested.samefile(candidate):
                    raise ValueError('Alias of reserved dataset')
        return dict(selected)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise PermissionError(f'Research data access denied ({purpose}): {path}. {exc}') from exc
