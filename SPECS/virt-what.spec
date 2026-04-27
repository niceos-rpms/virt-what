Name:           virt-what
Version:        1.27
Release:        1%{?dist}
Summary:        Detects the type of virtualization being used on the host
Summary(ru):    Определение типа виртуализации, используемой на хосте

License:        GPL-2.0-only
URL:            https://people.redhat.com/~rjones/virt-what/files/
Source0:        http://deb.debian.org/debian/pool/main/v/virt-what/virt-what_1.27.orig.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc

%description
virt-what is a small utility that detects the type of virtualization the system
is running under. It helps determine whether the host is bare metal or a guest,
and if virtualized, which virtualization technology is in use.

%description -l ru
virt-what — небольшая утилита для определения типа виртуализации, в которой
запущена система. Позволяет выяснить, работает ли система на физическом
оборудовании или в виртуальной среде, и если в виртуальной — то какая именно
технология виртуализации используется.

%prep
%autosetup -p1

%build
%configure
%make_build

%install
%make_install

%files
%{_libexecdir}/virt-what-cpuid-helper
%{_sbindir}/virt-what
%{_sbindir}/virt-what-cvm
%{_mandir}/man1/virt-what.1.gz
%{_mandir}/man1/virt-what-cvm.1.gz

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.27-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
