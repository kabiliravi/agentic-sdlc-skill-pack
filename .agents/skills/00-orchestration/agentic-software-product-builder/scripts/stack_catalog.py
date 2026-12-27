"""Planning allowances in USD, not vendor quotes. Rates are editable per plan."""
# Display name | allocation | unit | developer reference | pricing
DATA = """GitHub Free|0|seat|docs.github.com/rest|github.com/pricing
GitHub Team|4|seat|docs.github.com/rest|github.com/pricing
GitHub Projects|0|included|docs.github.com/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects|github.com/pricing
GitHub Issues|0|included|docs.github.com/rest/issues|github.com/pricing
GitHub Actions|0|included|docs.github.com/rest/actions|github.com/pricing
GitHub Releases|0|included|docs.github.com/rest/releases|github.com/pricing
GitHub Pages (static demo)|0|included|docs.github.com/rest/pages|docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
GitHub Packages|0|included|docs.github.com/rest/packages|github.com/pricing
GitHub Actions secrets|0|included|docs.github.com/rest/actions/secrets|github.com/pricing
GitHub Actions logs|0|included|docs.github.com/rest/actions|github.com/pricing
GitHub Dependabot|0|included|docs.github.com/rest/dependabot|github.com/pricing
GitHub Copilot Free|0|seat|docs.github.com/copilot|github.com/features/copilot/plans
GitHub Copilot Pro|10|seat|docs.github.com/copilot|github.com/features/copilot/plans
GitHub Copilot Business|19|seat|docs.github.com/rest/copilot|github.com/features/copilot/plans
Jira Cloud|10|seat|developer.atlassian.com/cloud/jira/platform/rest/v3/intro/|www.atlassian.com/software/jira/pricing
Azure DevOps|6|seat|learn.microsoft.com/rest/api/azure/devops/|azure.microsoft.com/pricing/details/devops/azure-devops-services/
Zoho Projects|5|seat|projects.zoho.com/api-docs|www.zoho.com/projects/pricing.html
Linear|10|seat|linear.app/developers/graphql|linear.app/pricing
GitLab|0|included|docs.gitlab.com/api/rest/|about.gitlab.com/pricing/
Bitbucket Cloud|4|seat|developer.atlassian.com/cloud/bitbucket/rest/|bitbucket.org/product/pricing
Jenkins|30|month|www.jenkins.io/doc/book/using/remote-access-api/|www.jenkins.io/
CircleCI|20|month|circleci.com/docs/api/v2/|circleci.com/pricing/
Local hardware|15|env|docs.docker.com/reference/api/engine/|docs.docker.com/engine/
Docker Compose|20|env|docs.docker.com/reference/api/engine/|docs.docker.com/compose/
Self-managed Kubernetes|100|env|kubernetes.io/docs/reference/kubernetes-api/|kubernetes.io/docs/setup/
GCP GKE|150|env|cloud.google.com/kubernetes-engine/docs/reference/rest|cloud.google.com/kubernetes-engine/pricing
GCP Cloud Run|15|env|cloud.google.com/run/docs/reference/rest|cloud.google.com/run/pricing
GCP Compute Engine|35|env|cloud.google.com/compute/docs/reference/rest/v1|cloud.google.com/compute/vm-instance-pricing
AWS EC2|35|env|docs.aws.amazon.com/AWSEC2/latest/APIReference/Welcome.html|aws.amazon.com/ec2/pricing/
AWS Lambda|10|env|docs.aws.amazon.com/lambda/latest/api/welcome.html|aws.amazon.com/lambda/pricing/
AWS ECS Fargate|45|env|docs.aws.amazon.com/AmazonECS/latest/APIReference/Welcome.html|aws.amazon.com/fargate/pricing/
AWS EKS|160|env|docs.aws.amazon.com/eks/latest/APIReference/Welcome.html|aws.amazon.com/eks/pricing/
Azure VM|35|env|learn.microsoft.com/rest/api/compute/|azure.microsoft.com/pricing/details/virtual-machines/
Azure AKS|120|env|learn.microsoft.com/rest/api/aks/|azure.microsoft.com/pricing/details/kubernetes-service/
Azure Container Apps|15|env|learn.microsoft.com/rest/api/resource-manager/containerapps/|azure.microsoft.com/pricing/details/container-apps/
Cloudflare Registrar|12|year|developers.cloudflare.com/registrar/|www.cloudflare.com/products/registrar/
Route 53 Domains|15|year|docs.aws.amazon.com/Route53/latest/APIReference/API_Operations_Amazon_Route_53_Domains.html|aws.amazon.com/route53/pricing/
Squarespace Domains (formerly Google Domains)|20|year|support.squarespace.com/hc/en-us/categories/200431268|domains.squarespace.com/
GoDaddy|25|year|developer.godaddy.com/doc|www.godaddy.com/domains
Cloudflare DNS|0|included|developers.cloudflare.com/api/resources/dns/|www.cloudflare.com/plans/
Route 53 DNS|0.5|month|docs.aws.amazon.com/Route53/latest/APIReference/Welcome.html|aws.amazon.com/route53/pricing/
Google Cloud DNS|0.2|month|cloud.google.com/dns/docs/reference/rest|cloud.google.com/dns/pricing
Registrar DNS|0|included|support.squarespace.com/|domains.squarespace.com/
BrowserStack|50|month|www.browserstack.com/docs/automate/api-reference|www.browserstack.com/pricing
Sauce Labs|50|month|docs.saucelabs.com/dev/api/|saucelabs.com/pricing
LambdaTest|50|month|www.lambdatest.com/support/api-doc/|www.lambdatest.com/pricing
Postman|20|seat|learning.postman.com/docs/developer/postman-api/intro-api/|www.postman.com/pricing/
Grafana Cloud k6|50|month|grafana.com/docs/grafana-cloud/testing/k6/|grafana.com/pricing/
BlazeMeter|100|month|help.blazemeter.com/apidocs/|www.blazemeter.com/pricing
Azure Load Testing|40|month|learn.microsoft.com/rest/api/loadtesting/|azure.microsoft.com/pricing/details/load-testing/
Grafana Cloud|25|month|grafana.com/docs/grafana/latest/developers/http_api/|grafana.com/pricing/
Datadog|30|month|docs.datadoghq.com/api/latest/|www.datadoghq.com/pricing/
Sentry|30|month|docs.sentry.io/api/|sentry.io/pricing/
Snyk|25|seat|docs.snyk.io/snyk-api|snyk.io/plans/
AWS Secrets Manager|5|month|docs.aws.amazon.com/secretsmanager/latest/apireference/|aws.amazon.com/secrets-manager/pricing/
Azure Key Vault|5|month|learn.microsoft.com/rest/api/keyvault/|azure.microsoft.com/pricing/details/key-vault/
Supabase|25|month|supabase.com/docs/reference/api/introduction|supabase.com/pricing
AWS RDS|50|env|docs.aws.amazon.com/AmazonRDS/latest/APIReference/Welcome.html|aws.amazon.com/rds/pricing/
GCP Cloud SQL|50|env|cloud.google.com/sql/docs/postgres/admin-api/rest|cloud.google.com/sql/pricing
Figma|20|seat|developers.figma.com/docs/rest-api/|www.figma.com/pricing/
Confluence|6|seat|developer.atlassian.com/cloud/confluence/rest/v2/|www.atlassian.com/software/confluence/pricing
AWS S3|5|month|docs.aws.amazon.com/AmazonS3/latest/API/|aws.amazon.com/s3/pricing/
Stripe|0|usage|docs.stripe.com/api|stripe.com/pricing
Auth0|35|month|auth0.com/docs/api|auth0.com/pricing
PagerDuty|25|seat|developer.pagerduty.com/api-reference/|www.pagerduty.com/pricing/"""
TOOLS = {}
for line in DATA.splitlines():
    name, amount, unit, api, pricing = line.split('|')
    TOOLS[name] = (float(amount), unit, 'https://' + api, 'https://' + pricing)

TRACK = 'GitHub Issues|Jira Cloud|Azure DevOps|Zoho Projects|Linear|GitLab'
HOST = 'GitHub Releases|GitHub Pages (static demo)|Local hardware|Docker Compose|Self-managed Kubernetes|GCP GKE|GCP Cloud Run|GCP Compute Engine|AWS EC2|AWS Lambda|AWS ECS Fargate|AWS EKS|Azure VM|Azure AKS|Azure Container Apps'
OPTIONS = {
    'Source control': 'GitHub Free|GitHub Team|GitLab|Bitbucket Cloud|Azure DevOps',
    'AI assistant': 'GitHub Copilot Free|GitHub Copilot Pro|GitHub Copilot Business|None',
    'Planning': 'GitHub Projects|Jira Cloud|Azure DevOps|Zoho Projects|Linear|GitLab',
    'Feature tracking': TRACK + '|None',
    'Issue tracking': TRACK + '|None',
    'Design and docs': 'GitHub Issues|Figma|Confluence',
    'UI': 'HTML and CSS|React|Next.js|Vue|Angular|None',
    'Backend': 'None|Node.js|Python FastAPI|Java Spring Boot|ASP.NET Core|Go',
    'Database': 'None|SQLite|PostgreSQL|Supabase|AWS RDS|GCP Cloud SQL',
    'Identity': 'None|GitHub OAuth|Auth0',
    'Payments': 'None|Stripe',
    'CI/CD': 'GitHub Actions|Jenkins|GitLab|Azure DevOps|CircleCI|Bitbucket Cloud',
    'Packages': 'GitHub Packages|GitLab|AWS S3|None',
    'Security': 'GitHub Dependabot|Snyk|None',
    'Secrets': 'GitHub Actions secrets|AWS Secrets Manager|Azure Key Vault',
    'Functional QA': 'GitHub Actions|BrowserStack|Sauce Labs|LambdaTest|Postman',
    'Performance QA': 'GitHub Actions|Grafana Cloud k6|BlazeMeter|Azure Load Testing',
    'Development': HOST, 'QA hosting': HOST, 'Production': HOST,
    'Domain': 'None|Cloudflare Registrar|Route 53 Domains|Squarespace Domains (formerly Google Domains)|GoDaddy',
    'DNS': 'None|Cloudflare DNS|Route 53 DNS|Google Cloud DNS|Registrar DNS',
    'Monitoring': 'GitHub Actions logs|Grafana Cloud|Datadog|Sentry',
    'On-call': 'GitHub Issues|PagerDuty|None',
    'Backups': 'None|AWS S3|Local hardware',
}
OPTIONS = {k: v.split('|') for k, v in OPTIONS.items()}
