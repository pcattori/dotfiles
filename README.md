# dotfiles

[config.toml](config.toml) selects which [tools](tools/) to install and configure.

Install [mise](https://mise.jdx.dev/getting-started.html) on macOS, then run the following commands.

```sh
git clone https://github.com/pcattori/dotfiles.git ~/dev/dotfiles
git clone https://github.com/pcattori/agents.git ~/dev/agents

mkdir -p ~/.config/mise
ln -s ~/dev/dotfiles/config.toml ~/.config/mise/config.toml
mise dot apply
mise bootstrap
```
