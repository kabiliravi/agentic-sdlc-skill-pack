"""naming registry and collision report."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

from workbook import book


def generate(ctx):
    rows = ctx.rows('project environment component resource owner','inputs/naming.csv')
    registry = [('Name','Owner','Review')]
    seen = set()
    for row in rows:
        name = '-'.join(token(v.lower()) for v in row[:4])
        status = 'duplicate' if name in seen else 'too long' if len(name)>63 else 'check provider rules'
        registry.append((name,row[4],status))
        seen.add(name)
    print(len(rows),'entries,',len(rows)-len(seen),'collisions')
    return {'naming-conventions.xlsx':book({'Registry':registry,
            'Patterns':[('Order','Review'), ('project-environment-component-resource','63 character draft limit')],
            'Exceptions':[registry[0],*(r for r in registry[1:] if r[2]!='check provider rules')]})}


if __name__ == '__main__':
    launch(__file__, 'naming registry and collision report', generate)
