Name:       harbour-aircraftwar

%{!?qtc_qmake:%define qtc_qmake %qmake}
%{!?qtc_qmake5:%define qtc_qmake5 %qmake5}
%{!?qtc_make:%define qtc_make make}
%{?qtc_builddir:%define _builddir %qtc_builddir}
Summary:    改编自微信游戏"飞机大战"，原本为Symbian/MeeGo开发，现移植到sailfish os。
Version:    2.1.0
Release:    1
Group:      Qt/Qt
License:    LICENSE
URL:        http://example.org/
Source0:    %{name}-%{version}.tar.bz2
Source100:  harbour-aircraftwar.yaml
Requires:   sailfishsilica-qt5 >= 0.10.9
BuildRequires:  pkgconfig(sailfishapp) >= 1.0.2
BuildRequires:  pkgconfig(Qt5Core)
BuildRequires:  pkgconfig(Qt5Qml)
BuildRequires:  pkgconfig(Qt5Quick)
BuildRequires:  desktop-file-utils

%description
改编自微信游戏"飞机大战"，原本为Symbian/MeeGo开发，现移植到sailfish os。


%prep
%setup -q -n %{name}-%{version}

%build
%qtc_qmake5 CONFIG+=SAILFISHOS

%qtc_make %{?_smp_mflags}

%install
%qmake5_install

%files
%{_bindir}
%{_datadir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/%{name}.png
