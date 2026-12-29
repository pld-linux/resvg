#
# Conditional build:
%bcond_without	static_libs	# static library

Summary:	SVG rendering library
Name:		resvg
Version:	0.51.0
Release:	1
License:	Apache v2.0 or MIT
Group:		Libraries
Source0:	https://github.com/linebender/resvg/releases/download/v%{version}/%{name}-%{version}.tar.xz
# Source0-md5:	cec839d92fe0022e0ad4dfafbc8d590a
URL:		https://github.com/linebender/resvg
BuildRequires:	cargo
BuildRequires:	cargo-c
BuildRequires:	rpmbuild(macros) >= 2.050
BuildRequires:	rust >= 1.87.0
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
%{?rust_req}
ExclusiveArch:	%{rust_arches}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
SVG rendering library.

%package devel
Summary:	Header files for resvg library
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description devel
Header files for resvg library.

%package static
Summary:	Static resvg library
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static resvg library.

%prep
%setup -q

%build
export RUSTFLAGS="%{rpmrustflags}"
%{__cargo} cbuild -v --offline --release --target %{rust_target} -p resvg-capi \
	--prefix %{_prefix} \
	--libdir %{_libdir} \
	--library-type cdylib \
	%{?with_static_libs:--library-type staticlib}

%install
rm -rf $RPM_BUILD_ROOT

export RUSTFLAGS="%{rpmrustflags}"
cargo cinstall -v --frozen --release --target %{rust_target} -p resvg-capi \
	--destdir $RPM_BUILD_ROOT \
	--prefix %{_prefix} \
	--includedir %{_includedir} \
	--libdir %{_libdir} \
	--library-type cdylib \
	%{?with_static_libs:--library-type staticlib}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc LICENSE-MIT README.md
%{_libdir}/libresvg.so.*.*.*
%ghost %{_libdir}/libresvg.so.0.51

%files devel
%defattr(644,root,root,755)
%{_libdir}/libresvg.so
%{_includedir}/resvg
%{_pkgconfigdir}/resvg.pc

%if %{with static_libs}
%files static
%defattr(644,root,root,755)
%{_libdir}/libresvg.a
%endif
