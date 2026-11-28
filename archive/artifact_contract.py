"""Compatibility and exact pairing for normalized trading policies.

Old artifacts without a contract require fresh training. Evaluation may use a
different registered split, but must keep feature order and execution semantics.
"""
import hashlib
import json
from pathlib import Path
import uuid

import config

ACCOUNT_FEATURES = [
    'balance_peak', 'equity_peak', 'free_margin_equity', 'used_margin_equity',
    'position_count', 'unrealized_equity', 'drawdown', 'recent_entry_count', 'volatility',
    'regime', 'same_direction_count', 'loss_streak', 'direction', 'position_age',
    'cooldown_remaining', 'time_flat', 'session_remaining_reciprocal',
]
# Hash code that defines model/training semantics. Config values are represented
# below; operational switches and the evaluation CLI's model name are not code
# compatibility changes. Dataset hashes already identify pipeline outputs.
IMPLEMENTATION_FILES = ('trading_env.py', 'custom_networks.py',
                        'train_agent.py', 'trading_evaluator.py', 'artifact_contract.py',
                        'selective_normalization.py')


def file_hash(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as file:
        for block in iter(lambda: file.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def verify_dataset_manifest(datasets, expected_instrument):
    """Reject legacy Spot inputs or modified splits before starting workers.

    Hashes bind processed data to the checksum-verified builder's provenance;
    they are not a claim that a model trained on it will be profitable.
    """
    if set(datasets) != {'train', 'val', 'test'}:
        raise ValueError('Dataset contract requires train, val and test splits')
    parents = {Path(path).resolve().parent for path in datasets.values()}
    if len(parents) != 1:
        raise ValueError('Dataset splits must share one provenance manifest')
    path = parents.pop() / 'dataset_manifest.json'
    if not path.is_file():
        raise ValueError('Missing Futures dataset manifest; run experiments/build_futures_dataset.py')
    manifest = json.loads(path.read_text(encoding='utf-8'))
    if manifest.get('instrument') != expected_instrument:
        raise ValueError('Dataset instrument differs from configured Futures market')
    if (manifest.get('pipeline') not in ('binance-usdm-causal-v4.10', 'binance-usdm-causal-v4.11')
            or manifest.get('interval') != '15m'
            or manifest.get('time_basis') != 'UTC candle-close decisions'):
        raise ValueError('Unsupported Futures dataset pipeline or timestamp semantics')
    for split, data_path in datasets.items():
        recorded = manifest.get('splits', {}).get(split, {}).get('sha256')
        if not Path(data_path).is_file() or file_hash(data_path) != recorded:
            raise ValueError(f'{split} dataset hash differs from verified manifest')
    return manifest, file_hash(path)


def env_contract(env):
    fields = ('initial_balance', 'leverage', 'transaction_fee', 'maker_fee',
              'funding_rate', 'funding_mode', 'spread_pct', 'slippage_model', 'slippage_bps',
              'max_positions', 'liquidation_margin_ratio', 'enable_gap_risk',
              'funding_oscillation', 'min_holding_steps', 'reentry_cooldown_steps',
              'entry_cost_penalty', 'FIXED_SL_MULT', 'FIXED_TP_MULT', 'FIXED_SIZE_PCT',
              'account_trade_window')
    return dict(revision='v4.11-historical-funding-settlement',
                historical_funding_order='after-intrabar-stops-before-next-action',
                observation_normalization='market-only-account-identity',
                episode_semantics='sampling-bootstrap-session-settlement-terminal',
                market_features=list(env.df.columns), account_features=ACCOUNT_FEATURES,
                feature_clip=config.FEATURE_CLIP_RANGE, actions=['hold', 'long', 'short'],
                preprocessing={key: getattr(config, key) for key in
                    ('TIME_FEATURE_COLS', 'DEAD_5M_FEATURES', 'REDUNDANT_TIME_FEATURES',
                     'COLLINEAR_FEATURES')},
                execution={key: getattr(env, key) for key in fields})


def new_contract(env, datasets, training_overrides=None):
    keys = ('MODE', 'RANDOM_SEED', 'NUM_ENVS', 'LEARNING_RATE', 'N_STEPS', 'BATCH_SIZE',
            'N_EPOCHS', 'GAMMA', 'GAE_LAMBDA', 'CLIP_RANGE', 'ENT_COEF', 'VF_COEF',
            'MAX_GRAD_NORM', 'TARGET_KL', 'N_TIME_FEATURES', 'PARTIAL_FILL_PROB',
            'TOTAL_STEPS')
    training = {key: getattr(config, key) for key in keys}
    training.update(training_overrides or {})
    # Extending a run's duration is allowed; changing PPO/risk/data parameters is not.
    requested_total_steps = training.pop('TOTAL_STEPS')
    root = Path(__file__).parent
    recipe = dict(environment=env_contract(env), training=training,
                  datasets={key: file_hash(path) for key, path in datasets.items()},
                  implementation={name: file_hash(root / name) for name in IMPLEMENTATION_FILES})
    recipe_id = hashlib.sha256(json.dumps(recipe, sort_keys=True).encode()).hexdigest()
    return dict(format=2, run_id=uuid.uuid4().hex, recipe_id=recipe_id,
                requested_total_steps=requested_total_steps, **recipe)


def bind_contract(model, vec, contract):
    model.artifact_contract = contract
    vec.artifact_contract = contract


def model_zip(path):
    path = Path(path)
    return path if path.suffix == '.zip' else Path(str(path) + '.zip')


def pair_manifest_path(model_path):
    return model_zip(model_path).with_suffix('.contract.json')


def save_model_pair(model, model_path, vec_path):
    """Write metadata last: an interrupted save is rejected on the next load."""
    vec = model.get_vec_normalize_env()
    contract = getattr(model, 'artifact_contract', None)
    if not contract or vec is None or getattr(vec, 'artifact_contract', None) != contract:
        raise ValueError('Model and VecNormalize need the same artifact contract before saving')
    target = model_zip(model_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    Path(vec_path).parent.mkdir(parents=True, exist_ok=True)
    snapshot = dict(id=uuid.uuid4().hex, timesteps=int(model.num_timesteps))
    model.artifact_snapshot = vec.artifact_snapshot = snapshot
    vec.save(str(vec_path))
    model.normalizer_sha256 = file_hash(vec_path)
    model.save(str(target))
    metadata = dict(contract=contract, snapshot=snapshot, model_sha256=file_hash(target),
                    normalizer_sha256=model.normalizer_sha256)
    manifest = pair_manifest_path(target)
    temporary = manifest.with_suffix('.json.tmp')
    temporary.write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    temporary.replace(manifest)


def verify_saved_pair(model_path, vec_path, expected_recipe=None):
    manifest = pair_manifest_path(model_path)
    if not Path(vec_path).is_file():
        raise FileNotFoundError(f'Required VecNormalize missing: {vec_path}')
    if not manifest.is_file():
        raise ValueError(f'Missing artifact contract: {manifest}; fresh training is required')
    metadata = json.loads(manifest.read_text(encoding='utf-8'))
    if metadata['model_sha256'] != file_hash(model_zip(model_path)):
        raise ValueError('Model hash does not match saved pair contract')
    if metadata['normalizer_sha256'] != file_hash(vec_path):
        raise ValueError('Normalizer hash does not match saved model pair')
    if expected_recipe and metadata['contract']['recipe_id'] != expected_recipe['recipe_id']:
        raise ValueError('Checkpoint training/data/schema contract differs; use a fresh run directory')
    return metadata


def validate_evaluation(model, vec, raw_env, vec_path):
    from selective_normalization import validate_market_normalizer
    contract = getattr(model, 'artifact_contract', None)
    if not contract or getattr(vec, 'artifact_contract', None) != contract:
        raise ValueError('Missing or mismatched model/normalizer contract; fresh training is required')
    if (not getattr(model, 'artifact_snapshot', None)
            or model.artifact_snapshot != getattr(vec, 'artifact_snapshot', None)
            or model.artifact_snapshot['timesteps'] != model.num_timesteps):
        raise ValueError('Normalizer snapshot does not belong to this model timestep')
    if getattr(model, 'normalizer_sha256', None) != file_hash(vec_path):
        raise ValueError('Normalizer file does not belong to this model')
    if not vec.norm_obs or vec.clip_obs != 5.0 or vec.gamma != contract['training']['GAMMA']:
        raise ValueError('Observation normalization settings differ from the policy contract')
    validate_market_normalizer(vec, raw_env)
    if contract['environment'] != env_contract(raw_env):
        raise ValueError('Ordered feature schema or execution rules differ from training')
    root = Path(__file__).parent
    implementation = {name: file_hash(root / name) for name in IMPLEMENTATION_FILES}
    if contract['implementation'] != implementation:
        raise ValueError('Training/evaluation code version differs from the saved policy contract')
    if file_hash(raw_env.data_path) not in contract['datasets'].values():
        raise ValueError('Evaluation dataset is not a registered split of this training run')


def require_supported_mode(mode):
    if mode != 'ppo':
        raise ValueError('This environment uses Discrete(3) actions; only RecurrentPPO is supported (TQC requires Box)')
