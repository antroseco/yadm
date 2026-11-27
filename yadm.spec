Name:           yadm
Version:        3.5.0
Release:        %autorelease
Summary:        Yet Another Dotfiles Manager
BuildArch:      noarch

License:        GPL-3.0-only
URL:            https://yadm.io
Source0:        https://github.com/yadm-dev/yadm/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

Requires:       bash
Requires:       git-core
BuildRequires:  git-core

%description
yadm is a tool for managing a collection of files across multiple computers,
using a shared Git repository. In addition, yadm provides a feature to select
alternate versions of files based on the operating system or host name. Lastly,
yadm supplies the ability to manage a subset of secure files, which are
encrypted before they are included in the repository.

%prep
%autosetup


%build
# Pure shell script


%install
install -Dpm 0755 yadm   -t %{buildroot}%{_bindir}
install -Dpm 0644 yadm.1 -t %{buildroot}%{_mandir}/man1

install -Dpm 0644 completion/bash/yadm      -t %{buildroot}%{bash_completions_dir}
install -Dpm 0644 completion/fish/yadm.fish -t %{buildroot}%{fish_completions_dir}
install -Dpm 0644 completion/zsh/_yadm      -t %{buildroot}%{zsh_completions_dir}


%check
%{buildroot}%{_bindir}/yadm --version


%files
%license LICENSE
%doc README.md CHANGES CONTRIBUTORS
%{_bindir}/yadm
%{_mandir}/man1/yadm.1*
%{bash_completions_dir}/yadm
%{fish_completions_dir}/yadm.fish
%{zsh_completions_dir}/_yadm


%changelog
%autochangelog

