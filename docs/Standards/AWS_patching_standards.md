# Patching Standards

### Table of Contents:
- Ongoing Corrective Patching Maintenance
- Patching References

## Ongoing Corrective Patching Maintenance:

- Email Communication will be sent weekly on Mondays at 7:00 AM CT with reporting on any patches or vulnerabilities by environments for each App CI
- Patching will update minor and/or major versions of the application depending on the maintainer of the application and their versioning through the Linux ecosystem
- Maintenance will occur monthly starting at 10:00 PM CT following the schedule below and the maintenance patching will continue until completed;

| **Patching Cadence**            | **Environment**               |
| ------------------------------- | ----------------------------- |
| Second Wednesday of every month | Lab & Dev Corrective Patching |
| Third Wednesday of every month  | QA Corrective Patching        |
| Fourth Wednesday of every month | Staging Corrective Patching   |

If you have questions on the Wiz security control specific requirements or exceptions for your applications, please contact your cloud security architect: [Cybersecurity and Digital Risk (CDR) - CDR Application/System Cybersecurity Support | ServiceNow](https://united.service-now.com/now/nav/ui/classic/params/target/kb_view.do%3Fsysparm_article%3DKB0029812 "https://united.service-now.com/now/nav/ui/classic/params/target/kb_view.do%3fsysparm_article%3dkb0029812")

If you need assistance related to the deployment pipeline or templates, please contact your associated DevOps team for updates or redeployment of EC2 instances with the latest AMI.

For further assistance you may contact the Cloud engineering team, please submit a [Cloud Support Ticket](https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=6bf59ae6db72eb003be104c2ca961911 "https://united.service-now.com/hrportal?id=sc_cat_item&sys_id=6bf59ae6db72eb003be104c2ca961911")

## Patching References:

<ul>
  <li>Detection example of a Patching email notification: <a href="https://ual.sharepoint.com/:w:/r/sites/SecurityControlsinAWS/_layouts/15/Doc.aspx?sourcedoc=%7B451836C8-A1FB-45EB-9C11-F77F550DE3D9%7D&file=Patching%20Notification%20Template.docx&action=default&mobileredirect=true" title="Patching Notification Template Sharepoint Link">Patching Notification Template.docx</a></li>
  <li>Snapshot process to restore for patching: <a href="https://docs.aws.amazon.com/prescriptive-guidance/latest/backup-recovery/restore.html" title="AWS Backup and Recovery Documentation">https://docs.aws.amazon.com/prescriptive-guidance/latest/backup-recovery/restore.html</a></li>
  <li>How to patch a Linux Instance from AWS:
    <ul>
      <li><a href="https://ual.sharepoint.com/:w:/r/sites/SecurityControlsinAWS/Shared%20Documents/IDP%20Files/AWS%20Linux%20Patching.docx?d=wb46e2a27c5974673a8d3ba984f55f92a&csf=1&web=1&e=WT0vDI" title="AWS Linux Patching Sharepoint Link">AWS Linux Patching.docx</a></li>
      <li><a href="https://repost.aws/knowledge-center/ec2-linux-update-security-patches" title="AWS Repost EC2 Linux Update Security Patches">https://repost.aws/knowledge-center/ec2-linux-update-security-patches</a></li>
    </ul>
  </li>
  <li>How to patch a Windows instance from AWS:
    <ul>
      <li><a href="https://ual.sharepoint.com/:w:/r/sites/SecurityControlsinAWS/Shared%20Documents/IDP%20Files/AWS%20Windows%20patching.docx?d=wf60b00c99f49473295bd738e5ea0bf75&csf=1&web=1&e=UKfrdL" title="AWS Windows Patching Sharepoint Link">AWS Windows patching.docx</a></li>
      <li><a href="https://aws.amazon.com/blogs/mt/patching-your-windows-ec2-instances-using-aws-systems-manager-patch-manager/" title="AWS Blog on Patching Windows EC2 Instances">Patching your Windows EC2 instances using AWS Systems Manager Patch Manager | AWS Cloud Operations Blog</a></li>
    </ul>
  </li>
</ul>