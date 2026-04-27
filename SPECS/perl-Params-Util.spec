Name:           perl-Params-Util
Version:        1.102
Release:        1%{?dist}
Summary:        Simple standalone parameter-checking functions for Perl
Summary(ru):    Утилиты проверки параметров для Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Params-Util
Source0:        https://cpan.metacpan.org/authors/id/R/RE/REHSACK/Params-Util-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      %{_arch}

# RU: Не публикуем private Perl-библиотеки и убираем мусорные requires.
# EN: Do not publish private Perl libraries and filter out noisy requires.
%{?perl_default_filter}
%global         __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(Scalar::Util\\)$
%global         __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(XSLoader\\)$

# RU: Инструменты сборки.
# EN: Build tooling.
BuildRequires:  gcc
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.52

# RU: Зависимости модуля (используются при сборке и во время выполнения).
# EN: Module dependencies (used for both build and runtime).
BuildRequires:  perl(Capture::Tiny)
BuildRequires:  perl(Config::AutoConf)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(File::Spec) >= 0.82
BuildRequires:  perl(overload)
BuildRequires:  perl(Scalar::Util) >= 1.18
BuildRequires:  perl(strict)
BuildRequires:  perl(vars)
BuildRequires:  perl(XSLoader) >= 0.22

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(File::Spec::Functions)
BuildRequires:  perl(Test::Harness)
BuildRequires:  perl(Test::More) >= 0.47

# RU: Runtime-зависимости.
# EN: Runtime dependencies.
Requires:       perl(Scalar::Util) >= 1.18
Requires:       perl(XSLoader) >= 0.22

%description
Params::Util provides a small set of importable utility functions that make
parameter validation and checking significantly easier in Perl code.

%description -l ru
Params::Util предоставляет небольшой набор импортируемых функций,
существенно упрощающих проверку аргументов и параметров в Perl-коде.
Модуль ориентирован на простоту, минимальные накладные расходы и
повторное использование в других библиотеках.

%prep
%autosetup -n Params-Util-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    OPTIMIZE="%{optflags}" \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%check
# RU: Включаем AUTOMATED_TESTING для полного тестового прогона.
# EN: Enable AUTOMATED_TESTING for a more complete test run.
AUTOMATED_TESTING=1 %make_build test

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f %{name}.files
%license LICENSE
%doc Changes

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.102-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
