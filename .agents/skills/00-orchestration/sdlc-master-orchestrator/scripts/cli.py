"""input inventory and gate register."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

def generate(ctx):
    parent = checked(ctx.root,'inputs')
    entries = []
    for path in sorted(parent.rglob('*')):
        if not path.is_file() or path.suffix.lower() not in {'.txt','.md','.csv','.pdf','.docx','.xlsx','.drawio','.json','.yaml'}:
            continue
        rel = path.relative_to(ctx.root).as_posix()
        if any(part.startswith('.') for part in path.relative_to(parent).parts):
            continue
        ctx.read(rel)
        entries.append((f'SRC-{len(entries)+1:04}',rel,path.parent.name,'','','unreviewed',ctx.sources[rel]))
    require(entries, 'Add source documents under inputs/ first.')
    gates = ['requirements baseline','roadmap and backlog','design review','implementation',
             'system tests','security review','release approval','hypercare exit']
    print(len(entries), 'sources. All gates pending evidence.')
    return {'input-manifest.csv': csv_file('source_id path document_type version owner approval_status checksum',entries),
            'gate-register.csv': csv_file('gate_id gate decision reviewer evidence_ref',
            [(f'GATE-{i:04}',gate,'pending','','') for i,gate in enumerate(gates,1)])}


if __name__ == '__main__':
    launch(__file__, 'input inventory and gate register', generate)
