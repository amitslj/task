---
title: How to resolve aws authentication issue on harness delegate due to HTTP and HTTPS proxy.
tags:
  - Harness
  - AWS
  - Delegates
---

## Purpose

How to resolve aws authentication issue on harness delegate due to HTTP and HTTPS proxy with error `Unable to locate credentials. You can configure credentials by running aws configure.`

If the `HTTP_PROXY` or `HTTPS_PROXY` is enabled on harness delegate `initscript.sh` or harness step/stage template scripts or pipeline step script it will cause an authentication issue with AWS as it won't be able to load the credentials.

```shell
Unable to locate credentials. You can configure credentials by running "aws configure".
```

![Delegate Proxy Error](../images/harness_delegate_proxy_error.png)

## Solution

!!! question "Assistance"

    Please go through the sample harness delegate initscript.sh below and if you still need assistance, please submit a github issue.

    [emoji search]: ../reference/icons-emojis.md#search

    - [x] [Github-Issue] - Click on the link to submit a new github issue for ECS infra template support.
    - [x] [Sample-Harness-Delegate initscript.sh]- Click on the link to view the sample harness delegate initscript.sh without HTTPS and HTTP proxy.

    [Github-Issue]: https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/issues/new/choose

    [Sample-Harness-Delegate initscript.sh]: https://github.com/United-Airlines-Org/Harness.Contributors.DRY-DelegateSetup/blob/master/dry-harness-delegate-onboarding/NextGen/CD/TechArea/Crew/config-profiles/prod/default/init-script.sh

To resolve aws authentication issue on harness delegate due to `HTTP_PROXY` or `HTTPS_PROXY` enablement, please follow below instructions steps.

* If you are running into AWS authentication issue on the harness delegate failing to locate credentials, then make sure to check if `HTTP_PROXY` and `HTTPS_PROXY` is enabled in the harness delegate initscript.sh script then remove it to fix the authentication failure.

```shell
export HTTP_PROXY=http://gateway2ndc.ual.com:80
export HTTPS_PROXY=http://gateway2ndc.ual.com:80
```

![Delegate Remove Proxy](../images/harness_delegate_remove_proxy.png)

!!! Tip "Remove HTTP_PROXY and HTTPS_PROXY"
	Please click on the [link](https://github.com/United-Airlines-Org/Harness.Contributors.DRY-DelegateSetup/commit/41a386a8e11b5933f01778a8505066c55b5aff59) to view sample github commit where the proxy has been removed from initscript.sh file to fix aws authentication issues on the harness delegate.

* If you're using custom script or template to authenticate into the AWS using `sts assume-role` make sure to unset the proxy before authentication.

```shell
  unset HTTP_PROXY
  unset HTTPS_PROXY

  export $(printf "AWS_ACCESS_KEY_ID=%s AWS_SECRET_ACCESS_KEY=%s AWS_SESSION_TOKEN=%s" \
    $(aws sts assume-role \
    --role-arn $HarnessDelegateRoleArn \
    --role-session-name cd-delegate \
    --query "Credentials.[AccessKeyId,SecretAccessKey,SessionToken]" \
    --output text))
```

!!! Tip "unset HTTP_PROXY and HTTPS_PROXY"
	Please go through the sample harness standardized [template](https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/settings/resources/templates/stgtcdecsinfratest/template-studio/Stage/?versionLabel=v1.0.1) script, where the HTTPS and HTTP proxy are disabled before authentication.

> Note: Please go through the Harness Delegate Configuration Profile Onboarding [documentation](../../../CICD-Platform/Delegates/configuration_profile_onboarding.md) if you haven't setup the profiles for delegates.
