"""Feedback and tracker workflows."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

def generate(ctx):
    platform = ctx.ask('Tracker (jira or ado)').lower()
    require(platform in ('jira','ado'),'Select jira or ado.')
    kind = ctx.ask('Verified story type from project settings')
    stories = ctx.rows('story_id epic_id title requirement_id acceptance','outputs/stories.csv')
    require(len({s[0] for s in stories}) == len(stories),'Duplicate external story IDs.')
    key = 'Issue Type,Summary' if platform == 'jira' else 'Work Item Type,Title'
    body = csv_file('type title External_ID Parent_External_ID Requirement Acceptance',
                    [(kind,title,sid,epic,req,ac) for sid,epic,title,req,ac in stories])
    print(len(stories),'rows. Verify parent and external ID field mappings before import.')
    return {'tracker-sync/'+platform+'-import.csv':body.replace('type,title',key,1),
            'tracker-sync/dry-run.md':'# Tracker preview\n\nNo tracker contacted. Reconcile external IDs, existing edits and parent links before import.\n'}


if __name__ == '__main__':
    from feedback import wizard
    launch(__file__, 'tracker CSV import', generate, wizard)
