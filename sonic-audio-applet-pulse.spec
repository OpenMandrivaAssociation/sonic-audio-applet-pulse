%define stable %([ "$(echo %{version} |cut -d. -f2)" -ge 80 -o "$(echo %{version} |cut -d. -f3)" -ge 80 ] && echo -n un; echo -n stable)
%define plasmaver %(echo %{version} |cut -d. -f1-3)
#define git 20240222
%define gitbranch Plasma/6.1
%define gitbranchd %(echo %{gitbranch} |sed -e "s,/,-,g")

Summary: Volume manager plasmoid
Name: sonic-audio-applet-pulse
Version: 6.6.5
Release: %{?git:0.%{git}.}1
License: GPLv2+
Group: Graphical desktop/SonicDE
Url: https://github.com/Sonic-DE/sonic-audio-applet-pulse
Source0: %url/archive/%version/%name-%version.tar.gz
BuildRequires: cmake(ECM)
BuildRequires: cmake(Qt6)
BuildRequires: cmake(Qt6Core)
BuildRequires: cmake(Qt6DBus)
BuildRequires: cmake(Qt6Widgets)
BuildRequires: cmake(Qt6Quick)
BuildRequires: cmake(Qt6Test)
BuildRequires: cmake(KF6ConfigWidgets)

# pending remame
# BuildRequires: cmake(KF6CoreAddons)
# BuildRequires: cmake(Plasma) >= 5.90.0
# BuildRequires: cmake(PlasmaQuick)
# BuildRequires: cmake(KF6Kirigami2)
# BuildRequires: cmake(KF6DocTools)
# BuildRequires: cmake(KF6GlobalAccel)
BuildRequires: %{_lib}SonicFrameworksCoreAddons-devel
BuildRequires: %{_lib}SonicDE-devel
BuildRequires: %{_lib}SonicFrameworksQuickUI-devel
BuildRequires: %{_lib}SonicFrameworksDocTools-devel
BuildRequires: %{_lib}SonicFrameworksKeybind-devel

BuildRequires: cmake(KF6Declarative)
BuildRequires: cmake(KF6I18n)
BuildRequires: cmake(KF6DBusAddons)
BuildRequires: cmake(KF6Notifications)
BuildRequires: cmake(KF6StatusNotifierItem)
BuildRequires: cmake(KF6KCMUtils)
BuildRequires: cmake(KF6Svg)
BuildRequires: cmake(KF6PulseAudioQt)
BuildRequires: sound-theme-freedesktop
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(libcanberra)
BuildRequires: gettext
BuildConflicts: pkgconfig(gconf-2.0)
Requires: pulseaudio
Requires: sound-theme-freedesktop
Recommends: pulseaudio-module-gsettings
BuildSystem: cmake
BuildOption: -DBUILD_QCH:BOOL=ON
BuildOption: -DKDE_INSTALL_USE_QT_SYS_PATHS:BOOL=ON
Conflicts: plasma-pa

%description
%summary

%files -f %{name}.lang
%{_qtdir}/plugins/plasma/kcms/systemsettings/kcm_pulseaudio.so
%{_datadir}/applications/kcm_pulseaudio.desktop
%{_qtdir}/qml/org/kde/plasma/private/volume
%{_libdir}/libplasma-volume.so*
%{_datadir}/qlogging-categories6/plasmapa.categories
%{_qtdir}/plugins/kf6/kded/audioshortcutsservice.so
%{_qtdir}/plugins/plasma/applets/org.kde.plasma.volume.so
