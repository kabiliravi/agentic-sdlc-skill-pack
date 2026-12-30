# Troubleshoot a Jenkins Docker build with the AI assistant

Use this exercise to practice moving from a failed build to a reviewed repair. The AI assistant is shared across the CLI skills. This example uses the [Jenkins skill](https://github.com/kabiliravi/agentic-devops/blob/main/.agents/skills/cicd/jenkins/README.md) from the DevOps repository. For provider setup, see [AI assistant settings](../../.agents/skills/common/README.md#terminal-coding-assistant).

The same approach works for other failures. Collect the first error, confirm where the command ran, review one change at a time and repeat the original check.

## 1. Rebuild once or open the existing failure

Restart the Jenkins skill so it loads the updated editor. From the installed Jenkins skill directory, run `.\start.ps1` on Windows or `sh start.sh` on Unix. Sign in to the intended controller using HTTPS or a verified tunnel.

This example uses fictional values throughout. Substitute your own values locally. Never paste tokens, passwords, private keys or full credential records into chat.

| Item | Example |
| --- | --- |
| Bitbucket workspace and repository | example-labs / demo-delivery |
| Jenkins job and branch | sandbox/catalog-check on main |
| Credential ID (label only) | demo-scm-reader |
| Local checkout | C:\Lab\demo-delivery |
| Pipeline file | catalog.Jenkinsfile |
| Docker host and deployment target | builder.example.invalid and app.example.invalid |

A full build can deploy. Check the target, approvals, parameters, revision and queue first. If you already have a matching failure, skip the rebuild.

1. Choose **Y Build history** on the connected Jenkins menu. Browse to the job and select a failed build. Use **N** for older runs. If you know the job and number, use **I Open console log** instead.
2. Search the console for `Error response from daemon` with **/**. Press **A** at the exception. The editor shows the local path to the temporary masked console, a preview and a space for your question.
3. Choose **F10 > AI > Sources** and add the matching local Jenkinsfile. Append ?Which mount failed, where is the source resolved, and what should I verify before changing it?? Press **Ctrl+O** once to review the selected parts. Choose **E** to edit or **S** to send.
4. Exit the editor to return to the same console line. The temporary file is removed. Reopen the build to retrieve it again.

For a fresh run, use the connected Jenkins menu.

1. Press **R** for Guided build. Press **B** to browse or **T** to enter the full job name.
2. Press **P** to review parameters or **B** for build review. Confirm the environment and review the submission prompt. Approve one run only when deployment is safe.
3. Record the queue item and build number. If monitoring times out, use **Q** to continue tracking. Check the queue before submitting again.
4. Inspect the full masked console. Press **Q** to close it. Use **N** if shown to reach Troubleshoot. **F** reopens the console. **L** shows the summary. Press **A** to open AI diagnostics for this build.

### Keep the AI response with the incident

Interactive replies are saved while they arrive under `~/.config/skill-cli/reports/`. The path is above the viewer. Press **F9** to copy it for the incident export or **F8** to copy all loaded text. **Up** pauses following, **Down** returns to the bottom. **Esc** asks before cancellation. **S** after generation saves another Markdown copy. Check that the response finished before relying on its recommendations.

## 2. Confirm what failed

The example console shows a successful source checkout and Docker image inspection, followed by this error during container startup.

```text
invalid mount config for type "bind": bind source path does not exist: /etc/ssh/ssh_known_hosts
```

The summary identifies this missing bind source automatically. The masked console opens first. Press **F** to reopen it, search for the first exception with **/** and return with **Q**. Use **A** for automatic diagnostics or **V** to include a line range such as 35-48 in the AI draft (up to 40 lines and 2400 characters). Review it for secrets. The full view stays in memory and masks common secret patterns and shell commands. Console responses over 4 MiB require inspection in Jenkins. Include the read-only mount and pipeline filename. Avoid pasting the complete console. If the first failure differs, diagnose that failure before following this repair.

A successful checkout establishes that the initial source fetch worked. The daemon could not find the requested bind source when it tried to start the container. This does not establish why it was absent or which host needs repair.

## 3. Move from advice to reviewed actions

In the AI editor choose **F10 > AI > Repair with agent**. Alternatively submit `/agent` with **Ctrl+O** in the full-screen editor. In line mode enter `/agent`. Select the local pipeline checkout, not the folder containing the assistant. Check the displayed path, provider and model. The agent receives excerpts of the evidence, draft and chat. Review every outbound preview, especially after switching providers.

Paste this as one request.

> Investigate this failed build using read-only actions only. Compare the local commit and Jenkinsfile with the revision Jenkins built. Locate the failing mount, all other pipelines that use it, and later SSH or SCP targets. Identify what is known about the Jenkins node and Docker daemon. Show the exact checks, their execution hosts and results. Do not modify files, credentials or infrastructure, run a build, or contact an unconfirmed remote host. Stop after the diagnosis.

Type **YES** only when the displayed request or action matches your intent. A command can write files or contact services even when described as a test. Commands start on the machine running the assistant. A local project selection does not establish an SSH session. If remote access is unavailable, ask the host administrator for the checks below.

### Guided repair from the selected build

After **Q**, choose **M Docker SSH mount** in Troubleshoot. **E** saves an incident bundle.
Use **J** in Ansible configuration for repeatable provisioning. The guided repair below
covers an approved single daemon. Follow the manual checks if the endpoint differs.

Choose **G Guided fix**. The Linux Docker daemon needs `/etc/ssh/ssh_known_hosts`
before the build container can start. That public file lets SSH recognize the
deployment server. It contains no login key. The Jenkins controller, Docker
daemon and deployment server can be three different machines.

1. **G** checks accessible sibling Git checkout roots for a unique
   `<job>.Jenkinsfile`. Check the suggested file, revision, deployment hostname,
   image and user. Use the arrow keys and Enter or press a menu letter.
   **C** continues to host selection and defers verification to the Linux wizard.
   Choose **C** if unsure. **H** explains the options and **M** ignores the file
   suggestions for this run. Esc returns without connecting. With no unique match use **A** to choose a file or enter details yourself.
   Choose **S** for SSH, **K** for a login key or **L** on the Linux daemon.
   Guided SSH repair uses a single connection to a Linux host with python3 3.10+.
   Compare the displayed hostname with your inventory. Tab fills the suggested
   hostname and Enter confirms it. A separate sudo prompt is for Linux privileges.
2. Choose the fingerprint source using the table below. Confirm the exact
   deployment name. A differing name or daemon address prompts for correction.
   `host:22` becomes `host` and other ports use `[host]:port`. Changing the
   destination discards the workstation fingerprint for that attempt.

   | Source | What to do |
   |---|---|
   | Previously verified workstation key | If the wizard finds one matching entry in `~/.ssh/known_hosts`, choose **P** on the review screen only if independently verified and approved for system-wide trust. Only the fingerprint accompanies the public hints. |
   | Deployment server is the verified daemon machine | Type **LOCAL** at the fingerprint prompt to read its root-managed Ed25519 public host key. A shared address alone does not establish identity. |
   | Separate deployment server without a verified saved key | Obtain its SHA256 fingerprint from trusted inventory or its administrator using `ssh-keygen -E sha256 -lf /etc/ssh/ssh_host_ed25519_key.pub` on the destination console. Use the public file for the actual key algorithm. |

   **P** on the review screen and **LOCAL** automatically compare the offered key when the trust
   file is missing. No private key is read. If the comparison fails, stop and
   verify the destination and key with its owner.

3. With manual fingerprint input and a missing file choose **F** to retrieve the public key matching that
   independent fingerprint or **P** for a reviewed public known_hosts file
   already on the daemon host. **H** explains both options. **B** cancels.
   A mismatched fingerprint stops the repair. Check the whole proposed file
   before typing **INSTALL hostname** with the displayed daemon hostname.
   All entries become system-wide trust. Existing files stay untouched.
4. Confirm the local image and effective user. **SMOKE** authorizes a temporary
   container without network access. A pass verifies mount readability only.
   Return to Jenkins, check the parameters and approve a single rebuild if
   authorized. Review the SSH stage and final result. For rollback ask the host
   owner to remove only the unchanged new file after checking other users.

### Optional pipeline impact check

**A** accepts an absolute checkout directory or a single Jenkinsfile. It finds
literal mount references and SSH transfer markers so you can assess how many
jobs might share the dependency. Dynamic configuration can be missed. Check
the revision. Pick a Jenkinsfile by name using arrows and Enter.
Use **N** and **P** to page through longer lists. **L** opens the report,
**A** in the viewer prepares AI help and **Q** returns to file selection.
Selecting a file opens the settings review. Esc in the picker keeps the prior
selection. No build number or file index is needed. The SSH
transport stages them temporarily on the selected host. No Jenkinsfile,
credentials or approvals are included. **V** reopens results in this menu.
Skip the check entirely when you already know the deployment settings.


## 4. Establish the correct host

Use the same execution node, operating-system account and Docker environment as the build. Compare the Docker context, any DOCKER_HOST or DOCKER_CONTEXT overrides, and daemon identity with the approved inventory. Do not print the full environment.

```sh
docker context show
docker info --format '{{.Name}}'
```

On the confirmed Linux daemon host, inspect the source without printing key material.

```sh
stat -- /etc/ssh/ssh_known_hosts
test -f /etc/ssh/ssh_known_hosts && test -s /etc/ssh/ssh_known_hosts
```

If the file exists, investigate a different daemon, a dangling link, host provisioning changes or a different filesystem namespace. Stop before replacing any existing file. If the path is missing, ask who manages the system-wide trust file. It can affect multiple jobs.

## 5. Request a repair plan before approving changes

> Propose the smallest durable fix. Identify the exact host, owner, source of trusted SSH host keys, affected jobs, expected diff or host commands, verification and rollback. Prefer the existing provisioning mechanism. Do not apply this plan yet.

- **Missing host prerequisite.** Restore the approved known-hosts file from configuration management or a trusted backup. Verify hostnames, ports and public key fingerprints independently with the server owner. Preserve unrelated entries. An empty file cannot establish trust.
- **Incorrect source path.** If an approved trust file already exists elsewhere on every applicable daemon host, review a change to the source path only. Preserve the read-only destination. Check whether the pipeline uses that file later.
- **Unverified trust or uncertain host.** Stop and escalate. Do not disable host checking, accept unverified scan output, remove the mount blindly or rotate source checkout credentials to address this error.

After reviewing the plan, replace the placeholders in the next request.

> Apply only the reviewed change to [exact target] using [approved source]. Preserve the previous state for rollback. Show each command or diff before execution. Stop on unexpected output. Do not commit, push, deploy or rebuild.

For a repository change, review the diff and tests. Follow the normal review and merge process before expecting Jenkins to see it. For a host change, verify the correct file and ownership, and make the change durable in provisioning.

## 6. Verify before rebuilding

Use the same Docker endpoint, approved local image and runtime identity as the job. Replace the example image and adjust the user to match. The following optional smoke test creates a temporary container and runs a shell check only. Review it separately. It requires an image with /bin/sh.

```sh
docker run --rm --pull=never --network none \
  --mount type=bind,src=/etc/ssh/ssh_known_hosts,dst=/etc/ssh/ssh_known_hosts,readonly \
  --entrypoint /bin/sh example.invalid/ci/runner:demo \
  -c 'test -f /etc/ssh/ssh_known_hosts && test -s /etc/ssh/ssh_known_hosts && test -r /etc/ssh/ssh_known_hosts'
```

Exit 0 verifies a readable, nonempty file in the container. It does not verify the intended host keys. Confirm those against trusted inventory separately. If the test fails, keep the error and return to diagnosis.

Repeat step 1 once with the approved revision and parameters. Verify the new build number, commit, container startup, later SSH verification and final job result. If a new stage fails, record it separately. A passing mount test alone does not mean the deployment succeeded.

From chat, choose **F10 > AI > Apply recommendation** to have the agent verify the proposed fix and list remaining manual steps. In the agent use `/history` to inspect results, `/save` for an encrypted checkpoint if supported, and `/exit` to return the report to chat. In the editor, choose **F10 > AI > Save session report** to review and export readable Markdown. The viewer shows the saved path. To roll back, restore the previous managed file and permissions or revert the reviewed source change. Coordinate with the host owner before removing any newly provisioned shared file.

## References

[Docker bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) explains daemon-side paths and missing sources. [OpenSSH ssh-keyscan](https://man.openbsd.org/ssh-keyscan.1) explains the risk of trusting unverified scan results.
