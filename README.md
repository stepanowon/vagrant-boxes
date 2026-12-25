# vagrant-boxes

**Ubuntu 24.04 / 26.04 LTS** Vagrant box 백업 저장소입니다. box 파일은 GitHub Releases에 보관합니다.

> 개인 백업용 비공식 미러입니다. Chef, Canonical, alchemy-solutions와 관련이 없습니다.

## 제공 box

| Ubuntu | 원본 | Provider | 아키텍처 | 사용 방법 | Release |
|---|---|---|---|---|---|
| 24.04 | `bento/ubuntu-24.04` (202510.26.0) | VirtualBox, VMware | amd64, arm64 | 카탈로그 URL | [v202510.26.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/v202510.26.0) |
| 26.04 | `cloud-image/ubuntu-26.04` (20261212.0.0) | VirtualBox | amd64, arm64 | 카탈로그 URL | [ubuntu-26.04-20261212.0.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/ubuntu-26.04-20261212.0.0) |
| 26.04 | `bento/ubuntu-26.04` (202606.01.0) | VMware | amd64, arm64 | 내려받아 합치기 | [bento-ubuntu-26.04-202606.01.0](https://github.com/stepanowon/vagrant-boxes/releases/tag/bento-ubuntu-26.04-202606.01.0) |

## 요구 사항

- [Vagrant](https://developer.hashicorp.com/vagrant) 2.4.0 이상
- VirtualBox 또는 VMware (Workstation / Fusion)
- VMware를 사용할 경우 Vagrant VMware Utility와 플러그인

```bash
vagrant plugin install vagrant-vmware-desktop
```

호스트와 같은 아키텍처의 box를 사용하세요. x64 PC에서는 arm64 box를 실행할 수 없습니다.

## Ubuntu 24.04 (VirtualBox, VMware)

```ruby
Vagrant.configure("2") do |config|
  config.vm.box     = "stepanowon/ubuntu-24.04"
  config.vm.box_url = "https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json"
end
```

```bash
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json --provider virtualbox
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json --provider vmware_desktop
```

## Ubuntu 26.04 (VirtualBox)

```ruby
Vagrant.configure("2") do |config|
  config.vm.box     = "stepanowon/ubuntu-26.04"
  config.vm.box_url = "https://stepanowon.github.io/vagrant-boxes/ubuntu-26.04.json"
end
```

```bash
vagrant box add https://stepanowon.github.io/vagrant-boxes/ubuntu-26.04.json --provider virtualbox
```

## Ubuntu 26.04 (VMware)

파일이 2 GiB를 넘어 두 조각(`.part1`, `.part2`)으로 나누어 올렸습니다. 카탈로그 URL로는 받을 수 없고, 내려받아 합친 뒤 추가해야 합니다. 아래 예는 amd64이며 arm64는 `amd64`를 `arm64`로 바꿉니다.

### 1. 내려받기 ([GitHub CLI](https://cli.github.com/) 필요)

```bash
gh release download bento-ubuntu-26.04-202606.01.0 --repo stepanowon/vagrant-boxes --pattern "*amd64*" --pattern "SHA256SUMS-26.04.txt"
```

### 2. 합치기

Windows (PowerShell):

```powershell
cmd /c copy /b "bento-ubuntu-26.04-vmware-amd64.box.part1+bento-ubuntu-26.04-vmware-amd64.box.part2" "bento-ubuntu-26.04-vmware-amd64.box"
```

macOS / Linux:

```bash
cat bento-ubuntu-26.04-vmware-amd64.box.part1 bento-ubuntu-26.04-vmware-amd64.box.part2 > bento-ubuntu-26.04-vmware-amd64.box
```

### 3. 체크섬 확인

`SHA256SUMS-26.04.txt`의 값과 같아야 합니다.

```powershell
Get-FileHash .\bento-ubuntu-26.04-vmware-amd64.box -Algorithm SHA256
```

### 4. box 추가

```bash
vagrant box add bento-ubuntu-26.04-vmware-amd64.box --name stepanowon/ubuntu-26.04-vmware --architecture amd64
```

```ruby
Vagrant.configure("2") do |config|
  config.vm.box = "stepanowon/ubuntu-26.04-vmware"
end
```

## 체크섬

- 24.04, 26.04 VirtualBox: 카탈로그 JSON([24.04](https://stepanowon.github.io/vagrant-boxes/ubuntu-24.04.json), [26.04](https://stepanowon.github.io/vagrant-boxes/ubuntu-26.04.json))에 기록되어 있으며 Vagrant가 자동으로 검증합니다.
- 26.04 VMware: Release에 첨부한 `SHA256SUMS-26.04.txt`를 사용합니다.

## 계정 정보

bento box의 기본 계정은 `vagrant` / `vagrant`입니다. 공개된 계정이므로 로컬 개발과 테스트에만 사용하세요.

## 출처와 라이선스

- [chef/bento](https://github.com/chef/bento) (빌드 템플릿: Apache License 2.0)
- [alchemy-solutions/vagrant-cloud-images](https://github.com/alchemy-solutions/vagrant-cloud-images)
- box에 포함된 Ubuntu와 각 패키지는 해당 라이선스를 따릅니다.
- Ubuntu는 Canonical Ltd.의 상표입니다.
