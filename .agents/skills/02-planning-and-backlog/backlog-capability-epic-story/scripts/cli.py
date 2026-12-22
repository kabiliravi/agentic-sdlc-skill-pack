"""backlog workbook and tracker source."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

from workbook import book


def generate(ctx):
    rows = ctx.rows('capability epic story requirement_id acceptance','inputs/backlog.csv')
    caps, epics, stories = {}, {}, []
    for cap, epic, story, req, acceptance in rows:
        cid = caps.setdefault(cap,f'CAP-{len(caps)+1:04}')
        eid = epics.setdefault((cid,epic),f'EPIC-{len(epics)+1:04}')
        stories.append((f'STORY-{len(stories)+1:04}',eid,story,req,acceptance))
    print(len(caps),'capabilities,',len(epics),'epics,',len(stories),'stories')
    sheets = {'Capabilities':[('ID','Capability'), *((v,k) for k,v in caps.items())],
              'Epics':[('ID','Capability ID','Epic'), *((v,*k) for k,v in epics.items())],
              'Stories':[('ID','Epic ID','Story','Requirement','Acceptance'), *stories],
              'Requirement_Trace':[('Requirement','Story'), *((s[3],s[0]) for s in stories)]}
    return {'product-backlog.xlsx':book(sheets),
            'stories.csv':csv_file('story_id epic_id title requirement_id acceptance',stories)}


if __name__ == '__main__':
    launch(__file__, 'backlog workbook and tracker source', generate)
