---
layout: page
ref: coding-tools
title: Tools
permalink: /coding/tools/
description: The programming languages and the tools Nicolás Vaughan works with.
---

## What I write in

I write software mostly in [Python](https://www.python.org/): command-line tools, desktop programs with PySide6 (Qt) and plugins for KDE Plasma. Bash scripts take care of the builds and the smaller jobs. Much of my work with texts is done in XML: I encode them in [TEI](https://tei-c.org/), write ODD customisations with their RelaxNG schemas and Schematron rules, query the documents with XPath and transform them with XSLT, most often into [LaTeX](https://www.latex-project.org/), which I typeset with LuaLaTeX. I work in [Emacs](https://www.gnu.org/software/emacs/), and write Emacs Lisp (Elisp) for it: my own configuration and packages such as [py-schematron.el]({{ "/coding/" | relative_url }}#py-schematron-el). I have also written some TypeScript, for a VS Code extension. My code is on [GitHub](https://github.com/{{ site.github_username }}) and [Codeberg](https://codeberg.org/{{ site.codeberg_username }}).

## Tools I use

I use only [GNU/Linux](https://en.wikipedia.org/wiki/GNU/Linux_naming_controversy) on my machines.
Currently I am happily on the [Fedora Linux](https://fedoraproject.org/) distribution (version 45), with the [KDE Plasma](https://kde.org/plasma-desktop/) 6 desktop.
For many years I used the [Manjaro Linux](https://manjaro.org/) distribution, as well as (vanilla) [Arch Linux](https://archlinux.org/), but found them pretty unstable and hard to use on a daily basis.

My main editor, for writing and for coding, is [GNU Emacs](https://www.gnu.org/s/emacs/) (version 31), which I configure in Emacs Lisp. In it I keep my notes with [Org mode](https://orgmode.org/) and [Org-roam](https://www.orgroam.com/), write LaTeX with [AUCTeX](https://www.gnu.org/software/auctex/) and RefTeX, work with Git through [Magit](https://magit.vc/), and edit TEI with nxml-mode and my own [py-schematron.el]({{ "/coding/" | relative_url }}#py-schematron-el).
For TEI projects, ODD customisations and XSLT I also use [Oxygen XML Editor](https://www.oxygenxml.com/).
For quick edits I use Vim or Sublime Text, and [Visual Studio Code](https://code.visualstudio.com/) mostly to try my [Schematron Validator]({{ "/coding/" | relative_url }}#schematron-validator) extension.

In the terminal I use [Ghostty](https://ghostty.org/) with the [fish](https://fishshell.com/) shell and tmux, and a few command-line tools: ripgrep and fd to search, fzf, bat, eza, zoxide, atuin for the shell history, and delta to read diffs.

For Python I use [uv](https://docs.astral.sh/uv/), which takes care of the Python versions, the environments and the dependencies; for the tests, pytest.
I package my programs as RPMs for Fedora, built with rpmbuild and published on [Copr](https://copr.fedorainfracloud.org/), and as AppImages for other distributions.
The code is on [Codeberg](https://codeberg.org/{{ site.codeberg_username }}) and [GitHub](https://github.com/{{ site.github_username }}), which I use from the terminal with git, gh and Codeberg's API.
I use [Claude Code](https://claude.com/product/claude-code) for testing and publishing code.

Outside the editor, I run XSLT transformations and XPath queries with [Saxon](https://www.saxonica.com/), and validate and convert RELAX NG schemas with [Jing](https://relaxng.org/jclark/jing.html) and [Trang](https://relaxng.org/jclark/trang.html).
I typeset with LuaLaTeX from [TeX Live](https://tug.org/texlive/), with Biber for the bibliographies, which I keep in [Zotero](https://www.zotero.org/) with the Better BibTeX extension; [Pandoc](https://pandoc.org/) takes care of the other conversions between formats.

I built this website with the static site generator [Jekyll](https://jekyllrb.com); the design started from a theme by [S.V. Miller](https://svmiller.com/).
Its source code is available [on GitHub](https://github.com/{{ site.github_username }}/nivaca.github.io).
