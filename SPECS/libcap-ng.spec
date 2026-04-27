%bcond_with     32bit

Name:           libcap-ng
Version:        0.8.5
Release:        1%{?dist}

Summary:        The libcap-ng library provides interfaces for working with Linux capabilities
Summary(ru):    Библиотека libcap-ng предоставляет интерфейсы для работы с возможностями Linux (capabilities)
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            http://people.redhat.com/sgrubb/libcap-ng

Source0:        https://github.com/stevegrubb/libcap-ng/archive/refs/tags/v%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  python3-devel
BuildRequires:  python3-libs
BuildRequires:  swig

Provides:       libcap-ng-utils = %{version}-%{release}

%description
libcap-ng is a library that provides a convenient API for working with Linux POSIX capabilities. It helps
applications manage privileges in a more fine-grained way, and also ships utilities for inspecting and
analyzing capabilities on a system.

%description -l ru
libcap-ng — библиотека, предоставляющая удобный API для работы с POSIX-возможностями (capabilities) Linux.
Она помогает приложениям более гибко управлять привилегиями процесса и включает утилиты для анализа и
проверки возможностей в системе.

%package        -n python3-libcap-ng
Summary:        Python 3 bindings for libcap-ng
Summary(ru):    Python 3 bindings для libcap-ng
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
Requires:       %{name} = %{version}-%{release}
Requires:       python3

%description -n python3-libcap-ng
Python 3 bindings for libcap-ng, allowing capability and privilege management from Python code.

%description -l ru -n python3-libcap-ng
Модули Python 3 для работы с libcap-ng, позволяющие управлять возможностями (capabilities) и привилегиями
в системе из программ на Python.

%package        devel
Summary:        Development files for libcap-ng
Summary(ru):    Файлы для разработки libcap-ng
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
Header files, pkg-config metadata, and development symlinks for building applications against libcap-ng.

%description -l ru -n %{name}-devel
Заголовочные файлы, метаданные pkg-config и ссылки для разработки, необходимые для сборки приложений,
использующих libcap-ng.

%if %{with 32bit}
%package_32bit
# RU: Подпакет 32-bit формируется внешними макросами; добавление Summary/Description здесь может изменить их поведение.
# EN: The 32-bit subpackage is defined by external macros; adding Summary/Description here may alter their behavior.
%endif

%prep
%autosetup

%build
./autogen.sh

mkdir -pv build64
pushd build64
%configure64 --disable-static \
    --with-python3
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static \
    --without-python3
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%check
# RU: Оставлено без изменений: тесты запускаются от пользователя nobody через sudo.
# EN: Kept unchanged: tests are executed as the nobody user via sudo.
chown -Rv nobody .
sudo -u nobody -s /bin/bash -c "PATH=$PATH make -k check"

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%attr(0755,root,root) %{_libdir}/*.so.*
%{_bindir}/*
%{_mandir}/man8/*

%files -n python3-libcap-ng
%{python3_sitelib}/*

%files devel
%defattr(-,root,root)
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/*.h
%{_mandir}/man3/*
%{_mandir}/man7/*
%{_datadir}/aclocal/*.m4

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 0.8.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
