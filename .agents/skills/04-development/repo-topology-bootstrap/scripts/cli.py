"""repository inventory and topology."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

def generate(ctx):
    rows = ctx.rows('repository component owner visibility','inputs/repositories.csv')
    repos, components = {}, set()
    for repo,component,owner,visibility in rows:
        token(repo)
        require(visibility in ('private','internal','public'),'Choose private, internal or public.')
        require(component not in components,'Duplicate component assignment.')
        components.add(component)
        require(repos.setdefault(repo,(owner,visibility)) == (owner,visibility),'Conflicting repository settings.')
    print(len(repos),'repositories. No remote repositories created.')
    return {'repositories.csv':csv_file('repository component owner visibility',rows),
            'repository-plan.csv':csv_file('repository owner visibility action',
                [(k,*v,'review existence and approval') for k,v in repos.items()])}


if __name__ == '__main__':
    launch(__file__, 'repository inventory and topology', generate)
