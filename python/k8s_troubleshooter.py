
import sys

from kubernetes import client, config
from kubernetes.client.exceptions import ApiException
from kubernetes.config.config_exception import ConfigException
from urllib3.exceptions import HTTPError


# Function 1: Check pods
def check_pods(v1):

    pods = v1.list_namespaced_pod(
        namespace="default",
        _request_timeout=10
    )

    healthy = 0
    unhealthy = 0

    for pod in pods.items:
        name = pod.metadata.name
        issues = []

        if pod.status.phase == "Succeeded":
            print(f"[COMPLETED] {name}")
            continue

        if pod.status.phase != "Running":
            issues.append(f"Pod phase: {pod.status.phase}")

        if not pod.status.container_statuses:
            issues.append("Container statuses unavailable")

        for container in pod.status.container_statuses or []:

            if container.state and container.state.waiting:
                reason = container.state.waiting.reason
                issues.append(f"{container.name}: {reason}")

            if not container.ready:
                issues.append(f"{container.name} is not ready")

            if container.restart_count > 3:
                issues.append(
                    f"{container.name}: {container.restart_count} restarts"
                )

        if issues:
            unhealthy += 1
            print(f"[WARNING] {name}")

            for issue in issues:
                print(f"  - {issue}")

        else:
            healthy += 1
            print(f"[OK] {name}")

    print("\n--- POD HEALTH SUMMARY ---")
    print(f"Total pods: {len(pods.items)}")
    print(f"Healthy pods: {healthy}")
    print(f"Unhealthy pods: {unhealthy}")
    print(f"Completed pods: {len(pods.items) - healthy - unhealthy}")

    return unhealthy


# Function 2: Check nodes
def check_nodes(v1):

    nodes = v1.list_node(_request_timeout=10)
    unhealthy = 0

    for node in nodes.items:
        name = node.metadata.name
        ready = False

        for condition in node.status.conditions or []:

            if condition.type == "Ready":
                ready = condition.status == "True"

        if ready:
            print(f"[OK] Node {name} is Ready")

        else:
            unhealthy += 1
            print(f"[WARNING] Node {name} is NotReady")

    return unhealthy


# Function 3: Main program
def main():

    try:
        config.load_kube_config(context="minikube")
        v1 = client.CoreV1Api()

        print("=== KUBERNETES TROUBLESHOOTER ===")

        print("\n--- CHECKING PODS ---")
        unhealthy_pods = check_pods(v1)

        print("\n--- CHECKING NODES ---")
        unhealthy_nodes = check_nodes(v1)

        if unhealthy_pods > 0 or unhealthy_nodes > 0:
            print("\n[WARNING] Cluster issues detected")
            return 1

        print("\n[OK] Health checks passed")
        return 0

    except (ApiException, ConfigException, HTTPError, OSError) as error:
        print(f"[ERROR] Kubernetes check failed: {error}")
        return 2


if __name__ == "__main__":
    sys.exit(main())

