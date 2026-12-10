Name: keyscan
Version: 1.0
Release: alt1
Summary: ncurses keyboard display
License: GPL-2.0-or-later
Group: Development/Other
Packager: Avdeeva <t.avdey.01@yandex.ru>
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: gcc
BuildRequires: libncurses-devel

%description
Simple ncurses key event viewer.

%def_enable function_keys

%prep
%setup -q

%build
%autoreconf
%configure %{subst_enable function_keys}
%make_build

%check
%make_build check

%install
%makeinstall_std

%files
%_bindir/keyscan

%changelog
* Thu Dec 10 2026 Avdeeva <t.avdey.01@yandex.ru> 1.0-alt1
- Initial build.
