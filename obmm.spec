Name:          obmm
Version:       1.0.1
Release:       1%{?dist}
Summary:       Runtime library for the OBMM driver
License:       Mulan PSL v2
URL:           https://gitcode.com/openEuler/obmm

Source0: %{name}-%{version}.tar.gz
ExclusiveArch: aarch64
BuildRequires: kernel-headers
BuildRequires: make
BuildRequires: cmake
BuildRequires: gcc
BuildRequires: cmake-filesystem

Obsoletes:      libobmm < %{version}-%{release}
Provides:       libobmm = %{version}-%{release}

%global debug_package %{nil}

%global soversion 1

%package devel
Summary:        Development files for the OBMM driver
Requires:       %{name} = %{version}-%{release}
Obsoletes:      libobmm-devel < %{version}-%{release}
Provides:       libobmm-devel = %{version}-%{release}

%description
This package contains the OBMM library.

%description devel
This package contains the development files for the OBMM driver.

%prep
%setup -n %{name}-%{version}

# Verify version consistency between spec and source code
SOURCE_VERSION=$(cat VERSION 2>/dev/null || echo "VERSION file not found")
if [ "$SOURCE_VERSION" != "%{version}" ]; then
    echo "ERROR: Version mismatch!"
    echo "  Spec Version: %{version}"
    echo "  Source VERSION file: $SOURCE_VERSION"
    echo "  Please update spec Version to match source code VERSION file."
    exit 1
fi
echo "Version check passed: %{version}"

%build
mkdir -p build
cd build
cmake ../src/libobmm \
	-DCMAKE_INSTALL_PREFIX=%{_prefix}
%make_build

%install
cd build
%make_install DESTDIR=%{buildroot}

%files
%license License
%doc README.md
%{_libdir}/libobmm.so.%{version}
%{_libdir}/libobmm.so.%{soversion}

%files devel
%{_includedir}/libobmm.h
%{_libdir}/libobmm.so

%changelog
* Thu Nov 26 2026 zhangxinghao <zhangxinghao@kunlunit.com> - 1.0.1-1
- init libobmm
