# dotfiles

[config.toml](config.toml) selects my tools. Each directory under
[tools/](tools/) keeps the tool's mise declarations, dotfiles and shell
integration together.

## Install

Install [mise](https://mise.jdx.dev/getting-started.html) on macOS. Clone
[pcattori/dotfiles](https://github.com/pcattori/dotfiles) into `~/dev/dotfiles`
and [pcattori/agents](https://github.com/pcattori/agents) into `~/dev/agents`.

```sh
cd ~/dev/dotfiles
mkdir -p ~/.config/mise
ln -s "$PWD/config.toml" ~/.config/mise/config.toml
mise dot apply
mise bootstrap
```

Run `mise dot apply` first so the selected directories exist in
`~/.config/mise/conf.d/` when bootstrap checks Homebrew packages. On mise
2026.11.2 that check runs before bootstrap discovers newly linked tools.

## Migrate from the home directory layout

Save any local edits before updating the checkout. If your global config
is a symlink to the old `home/.config/mise/config.toml`, replace just that
link after updating.

```sh
cd ~/dev/dotfiles
readlink ~/.config/mise/config.toml
# Once you've confirmed it points to the old config
unlink ~/.config/mise/config.toml
ln -s "$PWD/config.toml" ~/.config/mise/config.toml
mise dot apply
mise bootstrap
```

The old links into `home/` will be dangling until mise relinks them.
Check `mise dot diff` afterward. If a regular file conflicts, save its changes
before replacing it.

## Select tools

Add a link to [config.toml](config.toml) for each tool you want, then run
`mise dot apply` and `mise bootstrap`. For example, [Neovim](tools/nvim/)
installs the editor, links its config files and sets up the shell's editor
preference. Keep the link named `nvim` because its dotfile group uses that path.

To stop managing a tool, unapply its deployed files and its module link
**before** deleting its profile entry. For example, to remove Neovim's links:

```sh
mise dot unapply --group nvim
mise dot unapply ~/.zsh/nvim.zsh
mise dot unapply ~/.config/mise/conf.d/nvim
```

Then remove the `nvim` entry from [config.toml](config.toml). Removing links
leaves installed tools and packages on disk.
