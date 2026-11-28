#readme generated in main branch.
#this is bug branch.
#updating new content to check conflicts.A push to main will copy every .py file in VPS-Prac onto the VPS. The workflow is in VPS-Prac/.github/workflows/deploy.yml. It checks out the repo and uploads class_variable.py, oop.py, oop_1.py, and oop_multiobject.py over SSH. Any new .py file you add at the repo root is included on the next push.

GitHub cannot reach the server until you do this once.

On the VPS

Pick the Linux user the workflow will log in as, for example deploy.
On your PC, create a key used only for this deploy:

ssh-keygen -t ed25519 -f $env:USERPROFILE\.ssh\vps_deploy -N '""'
Append the public key (vps_deploy.pub) to that user's ~/.ssh/authorized_keys on the VPS.
The files land in that user's home folder, in ~/app. Create it if you want to confirm the path before the first deploy: mkdir -p ~/app.
On GitHub

In the QMS-MN/VPS-Prac repo, open Settings → Secrets and variables → Actions and add:

Secret	Value
VPS_HOST
VPS IP or hostname
VPS_USER
SSH user, such as deploy
VPS_SSH_KEY
Full contents of the private key vps_deploy, including the BEGIN and END lines
Optional: VPS_PORT if SSH is not on port 22, and VPS_TARGET_DIR if you want a folder other than ~/app (for example /var/www/app).

Then push

Commit deploy.yml and push to main. The Deploy Python files to VPS action runs and copies the Python files. After it is green, check on the server with ls ~/app.

Pull requests and other branches do not deploy. Only a push to main does. I have not committed this file. Say if you want me to commit it.