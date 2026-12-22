"""requirements register."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

def generate(ctx):
    data = ctx.rows('type statement source priority owner acceptance_method','inputs/requirements.csv')
    require(len({r[1].casefold() for r in data}) == len(data), 'Duplicate requirement statements.')
    rows = [(f'REQ-{i:04}', *row, 'draft') for i,row in enumerate(data,1)]
    print(len(rows),'requirements for review')
    return {'requirements-register.csv':csv_file('requirement_id type statement source priority owner acceptance_method status',rows)}


if __name__ == '__main__':
    launch(__file__, 'requirements register', generate)
