# dotfiles

[config.toml](config.toml) selects what mise installs and configures.

- [agents/](agents/) contains shared instructions, skills, and references.
- [apps/](apps/) configures desktop applications.
- [tools/](tools/) configures command-line tools, shells, and runtimes.

Install [mise](https://mise.jdx.dev/getting-started.html) on macOS, then run the following commands.

```sh
git clone https://github.com/pcattori/dotfiles.git ~/dev/dotfiles

mkdir -p ~/.config/mise
ln -s ~/dev/dotfiles/config.toml ~/.config/mise/config.toml
mise dot apply
mise bootstrap
```

## How it works

**Each module is a directory** with a `mise.toml` that declares what to install
and configure. Related dotfiles live alongside it.

**[config.toml](config.toml) is a profile.** It selects modules by symlinking
their directories into `~/.config/mise/conf.d/`, where mise loads them as
global configuration. A work profile can select modules from multiple repositories.

**Setup happens in two steps.** `mise dot apply` creates the module symlinks
so mise can find them. `mise bootstrap` installs their dependencies and applies
their configuration.

**To add a module**, create its directory and `mise.toml`, then add an entry
to `config.toml`. See [tools/zsh/](tools/zsh/) for an example.
