# Fedora RPM tarifi (openSUSE Build Service ya da rpmbuild ile derlenir)
Name:           glance
Version:        1.1.0
Release:        1%{?dist}
Summary:        Click-through text overlay for the desktop
License:        MIT
URL:            https://github.com/Wizenghar/Glance
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  make
Requires:       python3
Requires:       python3-gobject
Requires:       gtk3
Requires:       gtk-layer-shell
Recommends:     libappindicator-gtk3
Suggests:       konsole

%description
Glance is a semi-transparent text box that stays on top of every window, in a
screen corner like an FPS counter, and lets mouse clicks pass through. It can
show app text, a text file, a terminal command's output, a Konsole tab, or live
Claude Code / Codex / OpenCode sessions.

%prep
%autosetup -n %{name}-%{version}

%build
# Derlenecek bir şey yok (Python betiği)

%install
%make_install PREFIX=%{_prefix}

%files
%license LICENSE
%doc README.md README.tr.md
%{_bindir}/glance
%{_datadir}/glance/
%{_datadir}/applications/glance.desktop
%{_datadir}/icons/hicolor/scalable/apps/glance.svg
%{_datadir}/icons/hicolor/symbolic/apps/glance-symbolic.svg
%{_metainfodir}/io.github.wizenghar.Glance.metainfo.xml

%changelog
* Sat Dec 05 2026 Wizenghar <64074469+Wizenghar@users.noreply.github.com> - 1.1.0-1
- First RPM package
