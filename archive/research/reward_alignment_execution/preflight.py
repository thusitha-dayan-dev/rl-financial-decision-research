"""Pinned TRAIN timestamp/schema admission only; no price features or model work."""
import json
import pandas as pd
import pyarrow.parquet as pq
from research_access import require_access
from research.reward_alignment_execution import adapter as a,common as c

def run():
    target=c.HERE/'data_preflight.json'
    if target.exists():raise FileExistsError('Verify/reuse the existing preflight')
    a.verify_sources();registry=c.read(c.ROOT/'research/data_use_registry.json')
    require_access(c.DATA,'development')
    c.check(c.sha(c.DATA)==c.DATA_SHA and c.sha(c.TRANSFORM)==c.TRANSFORM_SHA,'Pinned TRAIN/transform identity')
    parquet=pq.ParquetFile(c.DATA)
    metadata=json.loads(parquet.schema_arrow.metadata[b'pandas'])
    columns=metadata['index_columns']
    c.check(len(columns)==1 and isinstance(columns[0],str),'Explicit stored timestamp index required')
    timestamps=parquet.read(columns=columns).column(0).to_pandas()
    index=pd.DatetimeIndex(pd.to_datetime(timestamps,utc=True))
    c.check(len(index)==132938 and index.is_unique and index.is_monotonic_increasing and not index.hasnans,'TRAIN index')
    for rule in registry['calendar_reservations']:
        lo=pd.Timestamp(rule['start_utc'],tz='UTC');hi=pd.Timestamp(rule['end_utc'],tz='UTC')+pd.Timedelta(days=1)
        c.check(not ((index>=lo)&(index<hi)).any(),'Reserved calendar overlap')
    starts=a.starts_for(index[:73133],1024);c.check(len(starts)>0,'No train opportunities')
    windows=[]
    for block,(lo,hi) in enumerate(c.BLOCKS[1:],1):
        valid=set(a.starts_for(index[lo:hi],1024))
        for ordinal in range(19):
            offset=ordinal*1024;c.check(offset in valid,'Gap in fixed mandate')
            windows.append(dict(block=block,ordinal=ordinal,start_row=lo+offset,terminal_row=lo+offset+1024))
    result=dict(passed=True,scope='TRAIN timestamp column and parquet schema only; cryptographic full-file checks, no model/price outcome interpretation',
        data_sha256=c.DATA_SHA,transform_sha256=c.TRANSFORM_SHA,registry_sha256=c.sha(c.ROOT/'research/data_use_registry.json'),
        rows=len(index),fit_eligible_starts=len(starts),all_57_windows_contiguous=len(windows)==57,windows=windows,
        market_feature_columns_read=[],index_columns_read=columns)
    c.save(target,result);print(json.dumps({k:v for k,v in result.items() if k!='windows'},indent=2))

if __name__=='__main__':run()
