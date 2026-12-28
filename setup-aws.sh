#!/usr/bin/env sh
set -e

aws cloudformation deploy \
  --stack-name GitHubOidcProvider \
  --template-file .aws/GitHubOidcProvider.yaml
aws cloudformation deploy \
  --stack-name IbkrSteuerrechnerGitHubActionsRole \
  --template-file .aws/GitHubActionsRole.yaml \
  --parameter-overrides GitHubOidcStackName=GitHubOidcProvider GitHubOrg=matdue RepositoryName=ibkr-steuerrechner \
  --capabilities CAPABILITY_IAM
