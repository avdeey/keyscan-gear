Name: keyscan
Version: 1.0
Release: alt1
Summary: ncurses keyboard display
License: GPL-2.0-or-later
Group: Development/Other
BuildRequires: autoconf automake gcc make libncurses-devel
%description
Simple ncurses key event viewer.
%prep
%setup -q -c -T
cp -a %{_sourcedir}/* .
%build
%autoreconf
%configure --enable-function-keys
%make_build
%check
%make_build check
%install
%makeinstall_std
%files
%_bindir/keyscan