## OneAgent Operator Integration using kubectl.

Here is a step-by-step script to install the Dynatrace OneAgent Operator on an EKS cluster with validation using helm/manifest.

### Prerequisites/Assumptions

* EKS cluster up and running.

* kubectl is configured to communicate with EKS cluster.

* Maintain your dynakube name as your cluster name  in "nativeFullStack.yaml"

* AWS CLI should be installed and configured with appropriate permissions on harness delegates.

* Ensure necessary IAM roles and permissions for EKS cluster has been provisioned.

* Dynatrace API token has been provided by monitoring/observability team for starter-kit purpose.


### Connect eks cluster

          aws eks update-kubeconfig --region ${region} --name $cluster_name --kubeconfig $kubeconfig_file


### Dynatrace operator installation and validations using helm
          
          ```sh
          
          echo "#####dynatrace operation installation using helm ##############"
          helm repo update
          if kubectl get pods -n dynatrace | grep -q "dynatrace-operator"; then
          echo "Dynatrace Operator is already installed"
          else
          helm install dynatrace-operator dynatrace/dynatrace-operator \
          --set apiUrl="https://ag.${env}.cyu.aws.ual.com:9999/e/${activegateid}/api" \
          --set apiToken="<+secrets.getValue("DT_PAAS_TOKEN")>" \
          --set "imageRef.repository=artifactorycloud.ual.com/l-docker/dynatrace/dynatrace-operator" \
          --set "imageRef.tag=v${dt_operator_version}" \
          --set "customPullSecret=jfrog-secret" \
          --set clusterName=${cluster_name} \
          --create-namespace \
          --namespace dynatrace \
          --atomic
          fi
          
          ```

#### Check and create cloud artifactory credentails with for dynatrace name

          ```sh
          
          if kubectl describe secrets/jfrog-secret -n dynatrace > /dev/null 2>&1
          then
           echo "#####################secret already exists to connect to artifactory in the dynatrace namespace##################################"
          else
          kubectl create secret docker-registry jfrog-secret \
            --namespace dynatrace \
            --docker-server=https://artifactorycloud.ual.com \
            --docker-username=<+secrets.getValue('account.CITemplate_Jfrog_User')> \
            --docker-password=<+secrets.getValue('account.CITemplate_Jfrog_Pwd')> \
            --docker-email=test@united.com
          echo "##################################jfrog-secret successfully created in the dynatrace namespace###################################"
          fi
          
          ```
          
#### Create a secret named dynakube for the Dynatrace Operator
#### Reference of dynakube name - recommanded "use your cluster name" in the "nativeFullStack.yaml" or values file if you are deploying through helm

          ```sh
          
          echo "###########api token for dynatrace################"
          if kubectl describe secrets/${cluster_name} -n dynatrace > /dev/null 2>&1
          then
           echo "###############################$dynakube API token already exists in the dynatrace namespace###############################"
          else
          kubectl -n dynatrace create secret generic ${cluster_name} \
          --from-literal="apiToken=<+secrets.getValue("DT_PAAS_TOKEN")>"
          echo "########################$dynakube successfully created in the dynatrace namespace############################################"
          fi
          
          ```

#### Clone branch from destination repo/branch to kubeconfig for dynakube deployment (nativeFullStack yaml)
##### You make sure to have the nativeFullStack.yaml file in the branch before cloning

          ```sh

          rm -rf $destreponame
          git clone --branch $branch "https://<+secrets.getValue('account.svcGhHarnessPswd')>@github.com/United-Airlines-Org/$destreponame.git" $destreponame
          # cp $destreponame/eks/$region/nativeFullStack-$env.yaml $kubeconfig_path/eks/$region/nativeFullStack-$env.yaml
          cd $destreponame/eks/$region
          ls -ltr

          ```

#### DynaKube Deployment

          ```sh
          
          # cd $kubeconfig_path
          
          kubectl apply -f nativeFullStack.yaml -n dynatrace      
          
          ```

#### Verify Deployment

          kubectl get $dynakube_name -n dynatrace
          
          kubectl get pods -n dynatrace

          kubectl get secrets -A


### Harness Pipelines & Repositories Reference

#### Sample Repository Reference for dynakube integration

        https://github.com/United-Airlines-Org/EHA.Plaform.Harness-Infra-Common/blob/feature/ecs-dynatrace-oneagent/eks/us-east-1/nativeFullStack-dev.yaml


#### Reference Pipeline with standard EKS-DT Integration template - "stg-eks-dt-integration"        

        https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/BaggageCargo/projects/EPQ/pipelines/DTIntegration/pipeline-studio?storeType=INLINE

#### Sample script Inputset Reference

        https://app.harness.io/ng/account/H6rHO8vtQYKelD_wgjnMpA/all/orgs/BaggageCargo/projects/EPQ/pipelines/DTIntegration/input-sets/deveast1?storeType=INLINE


!!! tip "Sample Script for Dynatrace One-Agent Operator"

    Please go through the below full Dynatrace One-Agent Operator installation script.

??? example "Expand to view sample script"

    === ":fontawesome-brands-aws:{ .aws } sample script"

          ```sh
          accountid="<+pipeline.variables.AccountID>"
          echo "$accountid"
          CREDS=$(aws sts assume-role --role-arn arn:aws:iam::${accountid}:role/HarnessCDDelegateRole --role-session-name harness-assume-role)
          export AWS_ACCESS_KEY_ID=`echo "$CREDS" | grep "AccessKeyId" | cut -d\" -f4`
          export AWS_SECRET_ACCESS_KEY=`echo "$CREDS" | grep "SecretAccessKey" | cut -d\" -f4`
          export AWS_SESSION_TOKEN=`echo "$CREDS" | grep "SessionToken" | cut -d\" -f4`
          aws sts get-caller-identity
          
          kubeconfig_file="<+pipeline.variables.kube_config_file>"
          echo "$kubeconfig_file"
          
          kubeconfig_path="<+pipeline.variables.kube_config_path>"
          echo "$kubeconfig_path"
          
          region="<+pipeline.variables.Region>"
          echo "$region"
          
          cluster_name="<+pipeline.variables.cluster_name>"
          echo "$cluster_name"
          
          dt_operator_version="<+pipeline.variables.dt_operator_v>"
          echo "$dt_operator_version"
          
          activegateid="<+pipeline.variables.activegate_id>"
          echo "$activegateid"
          
          env="<+pipeline.variables.Enviroment>"
          echo "$env"
          
          export KUBECONFIG="$kubeconfig_file"
          export KUBE_CONFIG_PATH="$kubeconfig_path"
          cat "$kubeconfig_file"
          cd "$kubeconfig_path"
          
          
          
          cluster_name="${cluster_name}"
              echo "cluster name is $cluster_name"
              rm -rf $kubeconfig_file
              aws sts get-caller-identity
          
          
          aws eks update-kubeconfig --region ${region} --name ${cluster_name} --kubeconfig ${kubeconfig_file}
          
          
          curl -L https://github.com/Dynatrace/dynatrace-operator/releases/download/v${dt_operator_version}/dynatrace-operator-v${dt_operator_version}.tgz -o dynatrace-operator-v${dt_operator_version}.tgz
          pwd
          ls -ltr
          
          curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3
          chmod 700 get_helm.sh
          ./get_helm.sh
          
          helm repo add dynatrace https://artifactorycloud.ual.com/artifactory/v-helm --username "<+secrets.getValue('account.CITemplate_Jfrog_User')>" --password "<+secrets.getValue('account.CITemplate_Jfrog_Pwd')>"
          helm push dynatrace https://artifactorycloud.ual.com/artifactory/v-helm --username "<+secrets.getValue('account.CITemplate_Jfrog_User')>" --password "<+secrets.getValue('account.CITemplate_Jfrog_Pwd')>"
          
          
          if kubectl get ns dynatrace > /dev/null 2>&1
          then
          echo "#####################dynatrace namespace already created##################################"
          else
          kubectl create ns dynatrace
          echo "#####################dynatrace namespace created now##################################"
          fi
          
          if kubectl describe secrets/jfrog-secret -n dynatrace > /dev/null 2>&1
          then
           echo "#####################secret already exists to connect to artifactory in the dynatrace namespace##################################"
          else
          kubectl create secret docker-registry jfrog-secret \
            --namespace dynatrace \
            --docker-server=https://artifactorycloud.ual.com \
            --docker-username=<+secrets.getValue('account.CITemplate_Jfrog_User')> \
            --docker-password=<+secrets.getValue('account.CITemplate_Jfrog_Pwd')> \
            --docker-email=test@united.com
          echo "##################################jfrog-secret successfully created in the dynatrace namespace###################################"
          fi
          
          echo "###########api token for dynatrace################"
          if kubectl describe secrets/${cluster_name} -n dynatrace > /dev/null 2>&1
          then
           echo "###############################$dynakube API token already exists in the dynatrace namespace###############################"
          else
          kubectl -n dynatrace create secret generic ${cluster_name} \
          --from-literal="apiToken=<+secrets.getValue("DT_PAAS_TOKEN")>"
          echo "########################$dynakube successfully created in the dynatrace namespace############################################"
          fi
          
          dtapitoken="<+pipeline.variables.dt_token_api>"
          echo $dtapitoken
          echo "#####dynatrace operation installation using helm ##############"
          helm repo update
          if kubectl get pods -n dynatrace | grep -q "dynatrace-operator"; then
          echo "Dynatrace Operator is already installed"
          else
          helm install dynatrace-operator dynatrace/dynatrace-operator \
          --set apiUrl="https://ag.${env}.cyu.aws.ual.com:9999/e/${activegateid}/api" \
          --set apiToken="<+secrets.getValue("DT_PAAS_TOKEN")>" \
          --set "imageRef.repository=artifactorycloud.ual.com/l-docker/dynatrace/dynatrace-operator" \
          --set "imageRef.tag=v${dt_operator_version}" \
          --set "customPullSecret=jfrog-secret" \
          --set clusterName=${cluster_name} \
          --create-namespace \
          --namespace dynatrace \
          --atomic
          fi
          
          branch="<+pipeline.variables.branch>"
          destreponame="<+pipeline.variables.destreponame>"
          env="<+pipeline.variables.Enviroment>"
          echo "$branch"
          echo "$destreponame"
          echo "$env"
          echo "### clone branch $branch with dynakube deployment to $kubeconfig_path"
          rm -rf $destreponame
          git clone --branch $branch "https://<+secrets.getValue('account.svcGhHarnessPswd')>@github.com/United-Airlines-Org/$destreponame.git" $destreponame
          # cp $destreponame/eks/$region/nativeFullStack-$env.yaml $kubeconfig_path/eks/$region/nativeFullStack-$env.yaml
          cd $destreponame/eks/$region
          ls -ltr
          
          kubectl apply -f nativeFullStack-$env.yaml -n dynatrace
          
          kubectl get Dynakube -n dynatrace
          
          echo "########Validations##########"
          kubectl get pods -A
          
          ```
