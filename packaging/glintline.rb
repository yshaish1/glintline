# Homebrew formula. The live copy is in https://github.com/yshaish1/homebrew-tap (Formula/glintline.rb).
class Glintline < Formula
  desc "Two-line zsh prompt with a glint of color, plus matching terminal themes"
  homepage "https://github.com/yshaish1/glintline"
  url "https://github.com/yshaish1/glintline/archive/refs/tags/v1.0.0.tar.gz"
  sha256 "14cae40cda45ca51c9f8ef9d27a657fa7cb7f7e8cd08589e6def450540565b92"
  license "MIT"

  def install
    pkgshare.install "glintline.zsh-theme", "glintline.plugin.zsh", "palette.json", "terminals"
  end

  def caveats
    <<~EOS
      To use glintline, add this line to the end of ~/.zshrc:
        source #{opt_pkgshare}/glintline.zsh-theme

      Matching colors for your terminal are in:
        #{opt_pkgshare}/terminals
    EOS
  end

  test do
    system "zsh", "-fc", "source #{pkgshare}/glintline.zsh-theme && _glint_precmd"
  end
end
