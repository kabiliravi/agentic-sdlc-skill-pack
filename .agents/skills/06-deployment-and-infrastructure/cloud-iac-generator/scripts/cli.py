"""Terraform provider and environment files."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

import re
import json


def generate(ctx):
    cloud = ctx.ask('Cloud (aws, azure, gcp)')
    env = token(ctx.ask('Environment slug'))
    region = token(ctx.ask('Approved region slug'))
    version = ctx.ask('Approved provider version X.Y.Z')
    require(re.fullmatch(r'\d+\.\d+\.\d+',version),'Supply an exact provider version.')
    providers = {'aws':('aws',{'region':region}), 'azure':('azurerm',{'features':[{}]}),
                 'gcp':('google',{'region':region})}
    require(cloud in providers,'Choose aws, azure or gcp.')
    provider,settings = providers[cloud]
    body = {'terraform':{'required_providers':{provider:{'source':'hashicorp/'+provider,'version':'= '+version}}},
            'provider':{provider:settings}, 'locals':{'environment':env,'region':region}}
    print('Provider configuration only. No state, credentials or resources created.')
    return {'iac/live/'+env+'/main.tf.json':json.dumps(body, indent=2)+'\n',
            'iac/plan-review.md':'# Review\n\nConfirm account, locked state, access, costs and service design before adding resources. Verify the selected provider pin before initialization.\n'}


if __name__ == '__main__':
    launch(__file__, 'Terraform provider and environment files', generate)
