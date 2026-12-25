Name:		kaffeine
Version:	2.1.0
Release:	1
Summary:	Media player for Plasma 6
Group:		Graphical desktop/KDE
License:	GPLv2+
Url:		https://apps.kde.org/kaffeine/
Source0:	https://invent.kde.org/multimedia/kaffeine/-/archive/v%{version}/kaffeine-v%{version}.tar.bz2
BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	cmake(ECM)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6Widgets)
BuildRequires:	cmake(Qt6Network)
BuildRequires:	cmake(Qt6Sql)
BuildRequires:	cmake(KF6CoreAddons)
BuildRequires:	cmake(KF6I18n)
BuildRequires:	cmake(KF6WidgetsAddons)
BuildRequires:	cmake(KF6WindowSystem)
BuildRequires:	cmake(KF6XmlGui)
BuildRequires:	cmake(KF6KIO)
BuildRequires:	cmake(KF6Solid)
BuildRequires:	cmake(KF6DBusAddons)
BuildRequires:	cmake(KF6DocTools)
BuildRequires:	pkgconfig(libvlc)
BuildRequires:	pkgconfig(libdvbv5)
Obsoletes:	kaffeine4 < 2.0.3
Obsoletes:	kaffeine-engine-xine
Obsoletes:	kaffeine-engine-gstreamer
Obsoletes:	%{_lib}kaffeine0

%description
Kaffeine is a media player for Plasma. Playback uses libVLC, and DVB
support uses libdvbv5.

%prep
%autosetup -n %{name}-v%{version}

%build
# %cmake does not pass a generator. The cooker build root has no make.
%cmake \
	-G Ninja \
	-DENABLE_VLC_BACKEND=ON \
	-DENABLE_FFMPEG_BACKEND=OFF
%ninja

%install
%ninja_install -C build

%find_lang %{name} --with-html --with-man

%files -f %{name}.lang
%{_bindir}/kaffeine
%{_datadir}/kaffeine/
%{_datadir}/solid/actions/*
%{_iconsdir}/hicolor/*/*/*
%{_datadir}/applications/org.kde.kaffeine.desktop
%{_datadir}/metainfo/org.kde.kaffeine.appdata.xml
%{_mandir}/man1/kaffeine.1.*
