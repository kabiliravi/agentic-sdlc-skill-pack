"""CI pipeline and release gates."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

def generate(ctx):
    repo = token(ctx.ask('Repository slug'))
    platform = ctx.ask('Platform (jenkins, github-actions, gitlab-ci, azure-pipelines)')
    stack = ctx.ask('Build tool (python, maven, gradle, npm)')
    commands = {'python':'python -m unittest discover -s tests','maven':'mvn -B verify',
                'gradle':'./gradlew check','npm':'npm ci && npm test'}
    require(stack in commands,'Choose a listed build tool.')
    cmd = commands[stack]
    templates = {
        'jenkins':('Jenkinsfile',"""pipeline {
  agent any
  stages {
    stage('Test') { steps { sh '%s' } }
    stage('Release review') { steps { input message: 'Approve promotion review?' } }
  }
}
"""),
        'github-actions':('.github/workflows/ci.yml',"""name: Test
on: [workflow_dispatch]
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - run: %s
"""),
        'gitlab-ci':('.gitlab-ci.yml',"""stages: [test]
test:
  stage: test
  script:
    - %s
"""),
        'azure-pipelines':('azure-pipelines.yml',"""trigger: none
pool:
  vmImage: ubuntu-latest
steps:
  - script: %s
    displayName: Test
""")}
    require(platform in templates,'Choose a listed CI platform.')
    name,template = templates[platform]
    base = 'pipelines/'+repo+'/'
    print('Test workflow only. Review trusted runner, dependency pins and promotion gates.')
    return {base+name:template % cmd,base+'pipeline-stage-matrix.csv':
        csv_file('stage status', [('test','draft'),('security','pending'),('approval','pending'),('deployment','disabled')])}


if __name__ == '__main__':
    launch(__file__, 'CI pipeline and release gates', generate)
