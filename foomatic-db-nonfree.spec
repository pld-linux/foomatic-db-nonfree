Summary:	Foomatic database with restricted drivers
Summary(pl.UTF-8):	Baza danych dla foomatic ze sterownikami z pewnymi zastrzeżeniami
Name:		foomatic-db-nonfree
Version:	20251122
Release:	1
# Postscript-*.xml: only verbatim redistribution
# epson-*: LGPL and Seiko Epson Corporation Software License Agreement
License:	distributable, LGPL and Seiko Epson Corporation
Group:		Applications/System
Source0:	https://www.openprinting.org/download/foomatic/%{name}-%{version}.tar.gz
# Source0-md5:	95b1f7b84a67d4138d9a73b417a11577
URL:		https://wiki.linuxfoundation.org/openprinting/database/foomatic
Requires:	foomatic-db-engine >= 4.0.20110615
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The collected knowledge about printers, drivers, and driver options in
XML files, used by foomatic-db-engine to generate PPD files.

%description -l pl.UTF-8
Całościowa informacja o drukarkach, sterownikach i opcjach sterowników
w postaci plików XML, używanych przez foomatic-db-engine do
generowania plików PPD.

%prep
%setup -q

%build
%configure

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# We don't need PPD files in this package
%{__rm} -r $RPM_BUILD_ROOT%{_datadir}/foomatic/db/source/PPD

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc COPYING ChangeLog README USAGE
%{_datadir}/foomatic/db/source/driver/*.xml
