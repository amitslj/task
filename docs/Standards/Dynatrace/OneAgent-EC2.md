## One Agent Integration with EC2

Integrating Dynatrace OneAgent in EC2 involves a couple of steps 

* **Download**
  
* **Install**

### wget command for downloading OneAgent

      wget -O Dynatrace-OneAgent-Linux.sh "https://ag.<YOUR_ENV>.cyu.aws.ual.com:9999/e/nic55601/api/v1/deployment/installer/agent/unix/default/latest?arch=x86&flavor=default" --header="Authorization: Api-Token xxxxx"

### OneAgent Installation command:

      sudo /bin/sh Dynatrace-OneAgent-Linux.sh --set-monitoring-mode=fullstack --set-host-group=(yourappci)-dev-aws --set-host-property=applicationci=(yourappci) --set-host-property=env=<your_env> --set-network-zone=ual.aws.<your_region>.<your_env>

### For Reference:

**Windows**:

https://docs.dynatrace.com/docs/setup-and-configuration/dynatrace-oneagent/installation-and-operation/windows/installation/install-oneagent-on-windows 

**Linux**:

https://docs.dynatrace.com/docs/setup-and-configuration/dynatrace-oneagent/installation-and-operation/linux/installation/install-oneagent-on-linux
