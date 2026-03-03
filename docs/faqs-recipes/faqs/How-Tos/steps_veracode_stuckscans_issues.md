----
title: How to act on veracode stuck scans and issues 
tags:
  - Veracode
----

Teams have started seeing issues on Veracode scans not being run or reflected even if the Harness CI pipeline was completed.
We are going to understand more about these issues, the action items to be taken and gather more understanding on the Veracode scans.

## Veracode Issues

There are three common issues seen:<br>
1. Request Incomplete<br>
2. Module selection required<br>
3. Scan failed to initiate as there is already a scan with the same name or a previous scan is in progress<br>

•	**Request Incomplete** issue happens when someone initiated a scan but did not upload the files to scan or the upload had empty directory. <br>
During **Request Incomplete** state, it won’t accept any new scans.

•	**Module Selection Required** state occurs in two scenarios:<br>
1.Initial Scan of the service.<br>
2.When significant code change with new dlls / libraries are added.<br>
In both the above scenarios, if the entry point is not selected, the sandbox scans are stuck with this error. <br>
During **Module Selection Required** state, it won’t accept any new scans.

•	If a scan is **deleted** or a previous scan is already **running**, you cannot re-run a scan which is a Veracode limitation and must wait for the scan to complete. <br>
During the **Previous Scan running/deleted** state, it won’t accept any new scans/run scan with same name.

## Solution

For any of the above issues, the team has to login to **veracode.ual.com** and try the following steps:<br>


1. Navigate to the appropriate veracode profile ('appci servicename') and then choose the appropriate sandbox ('servicename') with the failure to debug.<br>
![veracode profile](../images/veracodeprofilescreen.png)<br>
`Example of 'AML seatsrule-engine' profile where Module Selection was needed.`<br>
2. Navigate to the scan <tagvalue> having the issue and select it.<br>
![veracode sandbox](../images/veracodesandboxscreen.png)<br>
3. On the next screen choose the **ReviewModules** <br>
![veracode reviewmodules](../images/veracode_reviewmodules.png)<br>
4. Navigate to the tab **Advanced Mode** and search for the service dll and check that option.<br>
![veracode advancedmode](../images/veracode_advancedmode.png)<br>
5. Scroll all the way down and choose the **StartScan** option to run the scan.<br>


If there are stuck scans with no artifact uploaded, that is the **Request Incomplete** At that point, you can either delete the scan or, if there is no access to delete it yourself, you can reach out to security team at [CDR-DAST@united.com] to request assistance.<br>

![veracode deletescans](../images/veracode_deletescans.png)<br>

## Other Issues (Access Denied)

Teams have been lately seeing issues of **AccessDenied** in creating Sandbox scans for new services for which the sandbox is not created yet under their Veracode Profiles.<br>
We got a confirmation from security team that there has been a change in access level to restrict auto creation of sandbox using scripts.<br>

The workaround for now is to have the Sandbox created manually. To reduce the number of issues, the Security team has agreed to create a sandbox with ('servicename') whenever there is a new profile creation request coming in for ('appci servicename') <br>

## Support Details

- Submit a General Support request to the CDR team through the Jira Service Desk [here](https://united-dt.atlassian.net/servicedesk/customer/portal/2041/group/2041/create/2088).

> Note: Make sure the AppCI and Service Name follows the standard naming conventions
