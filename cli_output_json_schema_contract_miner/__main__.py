import argparse, json
from pathlib import Path
def typ(v):
    if isinstance(v,bool): return 'boolean'
    if isinstance(v,int) and not isinstance(v,bool): return 'integer'
    if isinstance(v,float): return 'number'
    if isinstance(v,str): return 'string'
    if isinstance(v,list): return 'array'
    if isinstance(v,dict): return 'object'
    if v is None: return 'null'
    return 'unknown'
def merge_schema(values):
    ts=sorted({typ(v) for v in values})
    schema={'type': ts[0] if len(ts)==1 else ts}
    if 'object' in ts:
        keys=sorted({k for v in values if isinstance(v,dict) for k in v})
        schema['properties']={k:merge_schema([v[k] for v in values if isinstance(v,dict) and k in v]) for k in keys}
        schema['required']=[k for k in keys if all(isinstance(v,dict) and k in v for v in values)]
    if 'array' in ts:
        items=[i for v in values if isinstance(v,list) for i in v]
        schema['items']=merge_schema(items) if items else {}
    return schema
def load_samples(path):
    text=Path(path).read_text(encoding='utf-8').strip()
    if not text: return []
    try: data=json.loads(text); return data if isinstance(data,list) else [data]
    except json.JSONDecodeError:
        return [json.loads(line) for line in text.splitlines() if line.strip()]
def main(argv=None):
    p=argparse.ArgumentParser(description='Mine JSON CLI output examples into a contract')
    p.add_argument('samples'); a=p.parse_args(argv)
    schema=merge_schema(load_samples(a.samples)); print(json.dumps(schema,indent=2,sort_keys=True))
if __name__=='__main__': main()
