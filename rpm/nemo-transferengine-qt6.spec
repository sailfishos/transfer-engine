Name:    nemo-transferengine-qt6
Version: 2.0.0
Release: 0
Summary: Transfer Engine for uploading media content and tracking transfers.
License: LGPLv2
URL:     https://github.com/sailfishos/transfer-engine/
Source0: %{name}-%{version}.tar.gz
Source1: %{name}.privileges
BuildRequires: pkgconfig(Qt6Core)
BuildRequires: pkgconfig(Qt6DBus)
BuildRequires: pkgconfig(Qt6Sql)
BuildRequires: pkgconfig(Qt6Test)
BuildRequires: pkgconfig(Qt6Qml)
BuildRequires: pkgconfig(Qt6Quick)
BuildRequires: pkgconfig(accounts-qt6)
BuildRequires: pkgconfig(quillmetadata-qt6)
BuildRequires: pkgconfig(nemonotifications-qt6) >= 1.0.4
BuildRequires: qt6-qttools-qdoc
BuildRequires: qt6-qttools-linguist
BuildRequires: qt6-qttools-qthelp-devel
BuildRequires: qt6-plugin-platform-minimal
BuildRequires: qt6-plugin-sqldriver-sqlite
BuildRequires: pkgconfig(qt6-boostable)
BuildRequires: pkgconfig(systemd)
Requires: libnemotransferengine-qt6 = %{version}
Requires(post): systemd

%description
%{summary}

%package -n libnemotransferengine-qt6
Summary: Transfer engine library.

%description -n libnemotransferengine-qt6
%{summary}

%package -n libnemotransferengine-qt6-devel
Summary: Development headers for transfer engine library.
Requires: libnemotransferengine-qt6 = %{version}

%description -n libnemotransferengine-qt6-devel
%{summary}

%package ts-devel
Summary:   Translation source for Sailfish Transfer Engine

%description ts-devel
Translation source for Sailfish Transfer Engine

%package tests
Summary:   Unit tests for Sailfish Transfer Engine

%description tests
Unit tests for Sailfish Transfer Engine

%package doc
Summary:   Documentation for Sailfish Transfer Engine
License:   BSD

%description doc
Documentation for Sailfish Transfer Engine

%prep
%setup -q -n %{name}-%{version}

%build
export PATH=$PATH:%{_qt6_bindir}
%qmake_qt6 "VERSION=%{version}"
%make_build
%make_build docs

%install
mkdir -p %{buildroot}/%{_datadir}/nemo-transferengine/plugins/sharing
mkdir -p %{buildroot}/%{_libdir}/nemo-transferengine/plugins/sharing
mkdir -p %{buildroot}/%{_libdir}/nemo-transferengine/plugins/transfer
%make_install

mkdir -p %{buildroot}/%{_docdir}/%{name}
cp -R doc/html/* %{buildroot}/%{_docdir}/%{name}/

mkdir -p %{buildroot}%{_datadir}/mapplauncherd/privileges.d
install -m 644 -p %{SOURCE1} %{buildroot}%{_datadir}/mapplauncherd/privileges.d

%post
if [ "$1" -eq 2 ]
then
    systemctl-user daemon-reload || :
    systemctl-user stop transferengine.service || :
fi

%post -n libnemotransferengine-qt6 -p /sbin/ldconfig

%postun -n libnemotransferengine-qt6 -p /sbin/ldconfig

%files
%license license.lgpl
%{_userunitdir}/transferengine.service
%{_libdir}/nemo-transferengine
%{_datadir}/nemo-transferengine
%{_bindir}/nemo-transfer-engine
%{_datadir}/dbus-1/services/org.nemo.transferengine.service
%{_datadir}/translations/*.qm
%{_datadir}/mapplauncherd/privileges.d/*

%files -n libnemotransferengine-qt6
%{_libdir}/*.so.*
%{_libdir}/qt6/qml/org/nemomobile/transferengine

%files -n libnemotransferengine-qt6-devel
%{_libdir}/*.so
%{_includedir}/TransferEngine-qt6
%{_datadir}/qt6/mkspecs/features/nemotransferengine-plugin-qt6.prf
%{_libdir}/pkgconfig/nemotransferengine-qt6.pc

%files ts-devel
%{_datadir}/translations/source/*.ts

%files tests
/opt/tests/nemo-transfer-engine-qt6

%files doc
%{_datadir}/doc/%{name}
