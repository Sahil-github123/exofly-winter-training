# Getting started: Ubuntu, the terminal, Git and ROS 2

New to Linux, the terminal or Git? Start here, before [Week 1](01-week1-foundation.md). Everyone in the team has been a beginner at this, so ask whenever something is unclear.

## 1. Install Ubuntu 22.04

We use **Ubuntu 22.04 LTS** (not the newest version) because ROS 2 Humble's packages and the ICUAS simulator both target 22.04.

1. **Back up your files first.** Installing a second operating system changes your disk's partitions.
2. Download the 22.04 desktop image from [releases.ubuntu.com/22.04](https://releases.ubuntu.com/22.04/).
3. Make a bootable USB stick: [Create a bootable USB stick](https://ubuntu.com/desktop/docs/en/latest/) (in the Ubuntu Desktop docs, under Installation).
4. Follow [Install Ubuntu Desktop](https://ubuntu.com/desktop/docs/en/24.04/tutorial/install-ubuntu-desktop/). The guide shows 24.04, but the steps are the same with the 22.04 image. Choose to install Ubuntu **alongside Windows** so you keep Windows.
5. If your laptop uses BitLocker or Intel RST, read the matching how-to in the [Ubuntu Desktop docs](https://ubuntu.com/desktop/docs/en/latest/) before installing.

Not sure about any step, especially partitioning? Ask a senior before you click Install.

## 2. Learn the terminal

1. [The Linux command line for beginners](https://ubuntu.com/tutorials/command-line-for-beginners) (Ubuntu's own tutorial, about 1 hour). Type every command yourself.
2. Then [MIT Missing Semester](https://missing.csail.mit.edu/), lecture 1 on the shell.

Commands you will use every day:

| Command | What it does |
| --- | --- |
| `pwd` | Show which folder you are in |
| `ls` | List the files in this folder |
| `cd folder` / `cd ..` | Go into a folder / go up one level |
| `mkdir name` | Make a new folder |
| `cp a b` / `mv a b` | Copy / move or rename a file |
| `rm file` | Delete a file (there is no recycle bin) |
| `cat file` | Print a file |
| `nano file` | Edit a file in the terminal (Ctrl+O saves, Ctrl+X exits) |
| `sudo apt install name` | Install a program |
| Tab key | Auto-complete names; press it often |
| Ctrl+C | Stop the running command |

## 3. Learn Git and GitHub

1. Make a [GitHub](https://github.com/) account if you don't have one.
2. Install Git and tell it who you are:
   ```
   sudo apt install git
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```
3. Watch [MIT Missing Semester](https://missing.csail.mit.edu/), the Git lecture.
4. Practise branching visually with [Learn Git Branching](https://github.com/pcottle/learnGitBranching) (the link to the live site is on that page). Do the "Introduction Sequence".
5. Practise the fork workflow on GitHub's test repo first: [Fork a repository](https://docs.github.com/en/pull-requests/how-tos/work-with-forks/fork-a-repo) walks you through forking and cloning `octocat/Spoon-Knife`.
6. Then follow [SUBMITTING.md](SUBMITTING.md) to fork this repo.

## 4. Install ROS 2 Humble (Track A in Week 2)

Track A needs this in Week 2. Track B can skip it for now.

1. Follow [ROS 2 Humble: Ubuntu (deb packages)](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html) and choose the **Desktop Install**.
2. Every new terminal needs ROS 2 loaded before `ros2` commands work:
   ```
   source /opt/ros/humble/setup.bash
   ```
   The beginner tutorials show how to add this to your `~/.bashrc` so it happens automatically.
3. Continue with the tutorials listed in [Track A](02-track-a-propulsion-avionics.md).

## When something breaks

- Read the **last** error line first. It usually says what is missing.
- Copy the exact error into a search engine. Most setup errors have been hit before.
- Still stuck after 45 minutes? Open a GitHub issue in this repo as [SUBMITTING.md](SUBMITTING.md) describes.
