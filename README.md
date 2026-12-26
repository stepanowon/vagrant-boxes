# vagrant-boxes

로컬 개발과 테스트에 사용할 Vagrant box를 보관하는 개인용 비공식 미러입니다. [GitHub Releases](https://github.com/stepanowon/vagrant-boxes/releases)에서 Linux와 FreeBSD의 **12개 릴리즈, 44개 box**를 제공합니다. 단일 파일로 제공하는 box는 42개이며, Ubuntu 26.04 VMware용 2개는 각각 두 조각을 합쳐 사용합니다. 모든 릴리즈에 `amd64`와 `arm64`가 있습니다.

## 다운로드

버전 링크를 열고 **Assets**에서 가상화 프로그램과 CPU에 맞는 파일을 선택하세요. Intel·AMD x64는 `amd64`, Apple Silicon 등 ARM64는 `arm64`입니다.

| 운영체제 | 원본 box | 버전 및 다운로드 | 지원 환경 | 설치 방법 |
|---|---|---|---|---|
| Ubuntu 24.04 LTS | `bento/ubuntu-24.04` | [202510.26.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/v202510.26.0) | VirtualBox, VMware | [카탈로그](#catalog) |
| Ubuntu 26.04 LTS | `cloud-image/ubuntu-26.04` | [20261212.0.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/ubuntu-26.04-20261212.0.0) | VirtualBox | [카탈로그](#catalog) |
| Ubuntu 26.04 LTS | `bento/ubuntu-26.04` | [202606.01.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-ubuntu-26.04-202606.01.0) | VMware | [분할 파일 병합](#merge) |
| AlmaLinux 10 | `bento/almalinux-10` | [202511.25.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-almalinux-10-202511.25.0) | VirtualBox, VMware | [직접 설치](#local) |
| Alpine Linux 3.23 | `rreye/alpine-3.23` | [20260526](https://github.com/stepanowon/vagrant-boxes/releases/tag/rreye-alpine-3.23-20260526) | VirtualBox, VMware | [직접 설치](#local) |
| CentOS Stream 10 | `bento/centos-stream-10` | [202510.26.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-centos-stream-10-202510.26.0) | VirtualBox, VMware | [직접 설치](#local) |
| Debian 13 | `bento/debian-13` | [202510.26.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-debian-13-202510.26.0) | VirtualBox, VMware | [직접 설치](#local) |
| Fedora | `bento/fedora-latest` | [202511.16.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-fedora-latest-202511.16.0) | VirtualBox, VMware | [직접 설치](#local) |
| FreeBSD 14 | `bento/freebsd-14` | [202510.26.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-freebsd-14-202510.26.0) | VirtualBox, VMware | [직접 설치](#local) |
| openSUSE Leap 16.0 | `bento/opensuse-leap-16.0` | [202510.26.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-opensuse-leap-16.0-202510.26.0) | VirtualBox, VMware | [직접 설치](#local) |
| Oracle Linux 9 | `bento/oraclelinux-9` | [202510.26.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-oraclelinux-9-202510.26.0) | VirtualBox, VMware | [직접 설치](#local) |
| Rocky Linux 10 | `bento/rockylinux-10` | [202512.01.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-rockylinux-10-202512.01.0) | VirtualBox, VMware | [직접 설치](#local) |

## 준비 사항

- [Vagrant](https://developer.hashicorp.com/vagrant) 2.4.0 이상과 VirtualBox 또는 VMware Workstation/Fusion을 설치합니다.
- VMware를 사용한다면 Vagrant VMware Utility를 설치하고 `vagrant plugin install vagrant-vmware-desktop`을 실행합니다.
- 아래 예제는 각각 빈 작업 폴더에서 시작합니다. `gh` 명령 대신 위 표의 링크에서 같은 파일을 직접 받아도 됩니다.

<a id="local"></a>

## 단일 box 파일로 설치하기

Debian 13을 VirtualBox에서 실행하는 예입니다. 다른 운영체제도 같은 순서로 설치합니다. 릴리즈마다 체크섬 파일 이름이 같으므로 다운로드 폴더를 구분하세요.

**1.** [GitHub CLI](https://cli.github.com/)로 원하는 파일과 같은 릴리즈의 체크섬을 받습니다.

```bash
gh release download bento-debian-13-202510.26.0 -R stepanowon/vagrant-boxes -p "bento_debian-13_202510.26.0_virtualbox_amd64.box" -p "SHA256SUMS.txt"
```

**2.** [SHA-256을 확인](#verify)한 뒤 box를 등록합니다. `local/debian-13`은 이 컴퓨터에서 사용할 이름입니다.

```bash
vagrant box add ./bento_debian-13_202510.26.0_virtualbox_amd64.box --name local/debian-13 --architecture amd64
vagrant init local/debian-13
vagrant up --provider virtualbox
vagrant ssh
```

VMware에서는 VMware용 파일을 받고 `vagrant up --provider vmware_desktop`을 실행합니다. ARM64에서는 파일명과 `--architecture` 값 모두 `arm64`를 사용합니다.

<a id="catalog"></a>

## Ubuntu 카탈로그로 설치하기

카탈로그에는 파일 URL과 SHA-256이 들어 있어 Vagrant가 다운로드와 검증을 처리합니다. 아래 내용을 `Vagrantfile`로 저장합니다.

```ruby
Vagrant.configure("2") do |config|
  config.vm.box = "stepanowon/ubuntu-24.04"
  config.vm.box_url = "https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json"
end
```

- [Ubuntu 24.04 카탈로그](https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json)는 `vagrant up --provider virtualbox` 또는 `vagrant up --provider vmware_desktop`으로 실행합니다.
- [Ubuntu 26.04 카탈로그](https://stepanowon.github.io/vagrant-boxes/ubuntu-26.04.json)는 위 두 줄의 `24.04`를 모두 `26.04`로 바꾸고 `vagrant up --provider virtualbox`로 실행합니다.

카탈로그에서 box만 미리 등록하려면 환경에 맞는 명령 하나를 선택하세요.

```bash
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json --provider virtualbox
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json --provider vmware_desktop
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-26.04.json --provider virtualbox
```

<a id="merge"></a>

## Ubuntu 26.04 VMware 분할 파일 합치기

같은 아키텍처의 두 조각을 순서대로 합칩니다. 아래는 `amd64` 예제입니다. ARM64에서는 모든 명령의 `amd64`를 `arm64`로 바꾸세요.

```bash
gh release download bento-ubuntu-26.04-202606.01.0 -R stepanowon/vagrant-boxes -p "*amd64.box.part*" -p "SHA256SUMS.txt"
```

`SHA256SUMS.txt`에는 두 아키텍처의 분할 파일 4개와 병합 파일 2개에 대한 해시가 있습니다. [체크섬 확인 방법](#verify)에 따라 먼저 두 조각을 확인하고, 병합 후 완성된 `.box`도 확인하세요.

**Windows PowerShell**

```powershell
cmd /c copy /b bento-ubuntu-26.04-vmware-amd64.box.part1+bento-ubuntu-26.04-vmware-amd64.box.part2 bento-ubuntu-26.04-vmware-amd64.box
```

**macOS / Linux**

```bash
cat bento-ubuntu-26.04-vmware-amd64.box.part1 bento-ubuntu-26.04-vmware-amd64.box.part2 > bento-ubuntu-26.04-vmware-amd64.box
```

병합 파일 검증이 끝나면 다음 명령으로 실행합니다.

```bash
vagrant box add ./bento-ubuntu-26.04-vmware-amd64.box --name stepanowon/ubuntu-26.04-vmware --architecture amd64
vagrant init stepanowon/ubuntu-26.04-vmware
vagrant up --provider vmware_desktop
```

<a id="verify"></a>

## SHA-256 확인하기

다운로드 폴더에서 아래 명령을 실행하고 파일별 결과를 `SHA256SUMS.txt`의 같은 파일명 옆에 있는 값과 비교합니다. 영문 대소문자는 구분하지 않습니다. 값이 다르면 해당 파일을 다시 받으세요.

**Windows PowerShell**

```powershell
Get-FileHash -Path .\*.box* -Algorithm SHA256 | Format-List Path, Hash
Get-Content .\SHA256SUMS.txt
```

**macOS / Linux**

```bash
shasum -a 256 *.box*
cat SHA256SUMS.txt
```

Linux에서 GNU coreutils를 사용한다면 `sha256sum --check --ignore-missing SHA256SUMS.txt`로 현재 폴더에 있는 파일만 자동 검사할 수 있습니다.

## 출처와 라이선스

- [Chef Bento](https://github.com/chef/bento) 빌드 템플릿은 Apache License 2.0을 따릅니다.
- Ubuntu 26.04 VirtualBox의 원본은 `cloud-image/ubuntu-26.04`입니다. [alchemy-solutions/vagrant-cloud-images](https://github.com/alchemy-solutions/vagrant-cloud-images)를 참고하세요.
- Alpine Linux의 원본은 `rreye/alpine-3.23`입니다.
- 각 운영체제와 포함된 패키지에는 해당 라이선스가 적용됩니다. Ubuntu는 Canonical Ltd.의 상표입니다.

이 저장소는 원본 제작사나 배포판의 공식 미러가 아닙니다. 기본 계정 정보가 공개된 개발용 이미지는 외부에 노출하지 마세요.
