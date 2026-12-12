---
name: ansible-automation
description: Write, structure and debug Ansible automation, covering inventories (static and dynamic), ad-hoc commands, playbooks, idempotent tasks and choosing modules over shell, variables and precedence, facts, handlers, templates with Jinja2, conditionals and loops, roles and collections (ansible-galaxy), Ansible Vault for secrets, check and diff mode, tags, privilege escalation, error handling (block/rescue, failed_when, changed_when), performance (forks, pipelining), testing with ansible-lint and Molecule, and common errors. Use when someone is automating server configuration or deployments with Ansible, writing a playbook or role, or debugging a failing Ansible run.
---

# Ansible Automation

## 1. Context

ansible-core version (`ansible --version`) and installed collections, control node OS, managed node OSs, how hosts are reached (SSH keys, bastion, WinRM for Windows), inventory source, and the full failing task output (run with `-v` to `-vvv` for more detail).

## 2. Inventory

```yaml
# inventory/production.yml
all:
  children:
    web:
      hosts:
        web1.example.com:
        web2.example.com:
    db:
      hosts:
        db1.example.com:
          ansible_user: admin
```
Group variables in `group_vars/<group>.yml`, host variables in `host_vars/<host>.yml`; dynamic inventory plugins for clouds (amazon.aws.aws_ec2, azure.azcollection.azure_rm, etc.). Test connectivity with `ansible all -i inventory/production.yml -m ansible.builtin.ping`.

## 3. Playbook example

```yaml
- name: Configure web servers
  hosts: web
  become: true
  vars:
    app_port: 3000
  tasks:
    - name: Install nginx
      ansible.builtin.apt:
        name: nginx
        state: present
        update_cache: true
        cache_valid_time: 3600

    - name: Deploy site config
      ansible.builtin.template:
        src: templates/site.conf.j2
        dest: /etc/nginx/conf.d/site.conf
        owner: root
        group: root
        mode: "0644"
      notify: Reload nginx

    - name: Ensure nginx is running
      ansible.builtin.service:
        name: nginx
        state: started
        enabled: true

  handlers:
    - name: Reload nginx
      ansible.builtin.service:
        name: nginx
        state: reloaded
```
`validate: nginx -t -c %s` fails on a conf.d snippet because it isn't a full nginx.conf. Instead, also notify a `Validate nginx` handler (`ansible.builtin.command: nginx -t`, `changed_when: false`) defined above `Reload nginx` (handlers run in definition order), and set `backup: true` on the template for rollback. Use fully qualified collection names (`ansible.builtin.copy`), quote file modes as strings, and name every task.

## 4. Idempotency

Prefer modules (`apt`, `dnf`, `copy`, `template`, `lineinfile`, `user`, `service`, `file`) over `shell`/`command`; when `command` is necessary, use `creates`/`removes`, `changed_when`, and `failed_when` so reruns don't report false changes. A second run of a good playbook should report `changed=0`.

## 5. Variables and precedence

Many levels of precedence exist: extra vars (`-e`) win over everything, role defaults lose to almost everything. Put tunables in `defaults/main.yml` of roles, environment values in `group_vars`, and avoid defining the same variable in many places. Use `ansible-inventory --graph --vars` and `debug` tasks to see effective values.

## 6. Roles and structure

```
roles/nginx/{tasks,handlers,templates,files,defaults,vars,meta}/
```
`ansible-galaxy init roles/nginx`, `requirements.yml` for collections/roles (`ansible-galaxy install -r requirements.yml`), small single-purpose roles, and a site playbook that composes them.

## 7. Secrets

Ansible Vault (`ansible-vault create group_vars/prod/vault.yml`, reference vault variables from normal vars files), `--ask-vault-pass` or a vault password file outside the repo, `no_log: true` on tasks handling secrets; or external secret stores via lookup plugins.

## 8. Safe runs

`--check --diff` for dry runs (some modules don't support check mode), `--limit` to target subsets, `--tags`/`--skip-tags`, `serial` for rolling updates, `block`/`rescue`/`always` for error handling, `max_fail_percentage` for fleets.

## 9. Common errors

- **UNREACHABLE**: SSH key/user/host issues; test `ssh user@host`; check `ansible_user`, `ansible_ssh_private_key_file`, bastion settings.
- **Missing sudo password**: `--ask-become-pass` or configure sudo.
- **Python not found on target**: set `ansible_python_interpreter` or install Python.
- **Module not found**: install the collection (`ansible-galaxy collection install community.general`).
- **YAML errors**: indentation, unquoted `{{ }}` at the start of a value (`"{{ var }}"`), colons in strings.
- **Undefined variable**: check scope and spelling, use `default()` filter for optional values.

## 10. Quality

ansible-lint in CI, Molecule for testing roles in containers/VMs, `yamllint`, and pinning collection versions.

## Output

Inventory and playbook/role files with FQCN modules, idempotent tasks with handlers, vault usage for secrets, the commands to run (check mode first), and a diagnosis of failures with fixes.
