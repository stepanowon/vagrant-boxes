# vagrant-boxes

**Ubuntu LTS** Vagrant box 백업 저장소입니다. 아래 box를 GitHub Releases에 보관합니다.

| Box | 버전 | 원본 | Provider |
|---|---|---|---|
| `stepanowon/ubuntu-26.04` | `20261212.0.0` | `cloud-image/ubuntu-26.04` ([alchemy-solutions/vagrant-cloud-images](https://github.com/alchemy-solutions/vagrant-cloud-images)) | VirtualBox |
| `stepanowon/ubuntu-24.04` | `202510.26.0` | `bento/ubuntu-24.04` ([chef/bento](https://github.com/chef/bento)) | VirtualBox, VMware Desktop |

> 개인 백업용 비공식 미러입니다. Alchemy Solutions, Chef, Canonical과 관련이 없습니다.

## 지원 환경

### Ubuntu 26.04 LTS

| Provider | 아키텍처 | 파일 | 크기 |
|---|---|---|---|
| VirtualBox | amd64 | [cloud-image-ubuntu-26.04-virtualbox-amd64.box](https://github.com/stepanowon/vagrant-boxes/releases/download/ubuntu-26.04-20261212.0.0/cloud-image-ubuntu-26.04-virtualbox-amd64.box) | 750 MB |
| VirtualBox | arm64 | [cloud-image-ubuntu-26.04-virtualbox-arm64.box](https://github.com/stepanowon/vagrant-boxes/releases/download/ubuntu-26.04-20261212.0.0/cloud-image-ubuntu-26.04-virtualbox-arm64.box) | 826 MB |

### Ubuntu 24.04 LTS

| Provider | 아키텍처 | 파일 | 크기 |
|---|---|---|---|
| VirtualBox | amd64 | [bento-ubuntu-24.04-virtualbox-amd64.box](https://github.com/stepanowon/vagrant-boxes/releases/download/v202510.26.0/bento-ubuntu-24.04-virtualbox-amd64.box) | 620 MB |
| VirtualBox | arm64 | [bento-ubuntu-24.04-virtualbox-arm64.box](https://github.com/stepanowon/vagrant-boxes/releases/download/v202510.26.0/bento-ubuntu-24.04-virtualbox-arm64.box) | 730 MB |
| VMware Desktop | amd64 | [bento-ubuntu-24.04-vmware-amd64.box](https://github.com/stepanowon/vagrant-boxes/releases/download/v202510.26.0/bento-ubuntu-24.04-vmware-amd64.box) | 790 MB |
| VMware Desktop | arm64 | [bento-ubuntu-24.04-vmware-arm64.box](https://github.com/stepanowon/vagrant-boxes/releases/download/v202510.26.0/bento-ubuntu-24.04-vmware-arm64.box) | 722 MB |

## 요구 사항

- [Vagrant](https://developer.hashicorp.com/vagrant) 2.4.0 이상
- VirtualBox 또는 VMware (Workstation / Fusion, Ubuntu 24.04만 지원)
- VMware를 사용할 경우 Vagrant VMware Utility와 플러그인

```bash
vagrant plugin install vagrant-vmware-desktop
```

## 빠른 시작

### Vagrantfile로 사용

Ubuntu 26.04:

```ruby
Vagrant.configure("2") do |config|
  config.vm.box     = "stepanowon/ubuntu-26.04"
  config.vm.box_url = "https://stepanowon.github.io/vagrant-boxes/ubuntu-26.04.json"
end
```

Ubuntu 24.04:

```ruby
Vagrant.configure("2") do |config|
  config.vm.box     = "stepanowon/ubuntu-24.04"
  config.vm.box_url = "https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json"
end
```

```bash
vagrant up
vagrant ssh
```

호스트에 맞는 아키텍처가 자동으로 선택됩니다.

### box만 추가

```bash
# Ubuntu 26.04 (VirtualBox)
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-26.04.json --provider virtualbox

# Ubuntu 24.04 (VirtualBox)
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json --provider virtualbox

# Ubuntu 24.04 (VMware)
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json --provider vmware_desktop
```

다른 아키텍처를 받으려면 `--architecture amd64` 또는 `--architecture arm64`를 붙입니다.

## 체크섬 (SHA-256)

Ubuntu 26.04:

```text
48dc5509cfb9045731babcc77ef1e78e5e0de246db342eb4ad5af3714e7c8764  cloud-image-ubuntu-26.04-virtualbox-amd64.box
78d560688e02eea635bb6e85ab38d193c1220c6d77bc969c5787202e6a227e5d  cloud-image-ubuntu-26.04-virtualbox-arm64.box
```

Ubuntu 24.04:

```text
70fdc74f3be4cfc0bb5aa1b7716e778c64e0fcb185168f6b1c4a2d511a22801d  bento-ubuntu-24.04-virtualbox-amd64.box
9ad66daadc14fca58724e7bf15e59c63d98c7fa8fb86d6c7b7732fa1d0cb4694  bento-ubuntu-24.04-virtualbox-arm64.box
2e18cee928a8c65cecaadf9ecf5b7c5d253017690a61906568914e033c6e624b  bento-ubuntu-24.04-vmware-amd64.box
c5899c743c423f7413f37598808e7648016a76d1642b7ea0759a44f98c845dfb  bento-ubuntu-24.04-vmware-arm64.box
```

PowerShell에서 확인:

```powershell
Get-FileHash .\cloud-image-ubuntu-26.04-virtualbox-amd64.box -Algorithm SHA256
```

## 기본 계정

| Box | 계정 | 접속 방법 |
|---|---|---|
| Ubuntu 26.04 | `vagrant` | SSH 키만 허용 (비밀번호 로그인 잠김). `vagrant ssh`로 접속합니다. |
| Ubuntu 24.04 | `vagrant` / `vagrant` | SSH 키 또는 비밀번호 |

공개된 계정과 키를 사용하므로 로컬 개발과 테스트에만 사용하세요.

## Ubuntu 26.04 참고 사항

Ubuntu 공식 클라우드 이미지에 cloud-init으로 `vagrant` 계정만 추가한 box입니다. 원본 설정에 따라 `/vagrant` 공유 폴더가 기본으로 꺼져 있습니다.

## 저장소 구성

```text
.
├── README.md
├── ubuntu-24.04.json   # Ubuntu 24.04 box 카탈로그 (GitHub Pages로 제공)
└── ubuntu-26.04.json   # Ubuntu 26.04 box 카탈로그 (GitHub Pages로 제공)
```

## 출처와 라이선스

- Ubuntu 26.04 box 빌드: [alchemy-solutions/vagrant-cloud-images](https://github.com/alchemy-solutions/vagrant-cloud-images) (Apache License 2.0)
- Ubuntu 24.04 box 빌드 템플릿: [chef/bento](https://github.com/chef/bento) (Apache License 2.0)
- box에 포함된 Ubuntu와 각 패키지는 해당 라이선스를 따릅니다.
- Ubuntu는 Canonical Ltd.의 상표입니다.
