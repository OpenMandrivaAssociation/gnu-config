Name:		gnu-config
Version:	2025.07.10.02.29.18
Release:	1
Source0:	gnu-config-%{version}.tar.xz
Source100:	check-update.sh
Source101:	package-source.sh
Summary:	The config.guess and config.sub scripts
URL:		https://savannah.gnu.org/projects/config
License:	GPL-2.0-or-later
Group:		Development/Tools
BuildRequires:	make
BuildRequires:	help2man
BuildArch:	noarch

%description
The config.guess and config.sub scripts that determine and validate
the architecture-vendor-os-libc triple, used by autoconf and a few
other build scripts

%prep
%autosetup -p1

%build
%make_build

%install
mkdir -p %{buildroot}%{_bindir} %{buildroot}%{_mandir}/man1
cp -a config.guess config.sub %{buildroot}%{_bindir}/
cp -a doc/*.1 %{buildroot}%{_mandir}/man1/

%files
%{_bindir}/*
%{_mandir}/man1/*.1*
