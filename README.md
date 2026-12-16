# vpngate-jp-pool

日本家庭宽带节点池：来自 [VPN Gate](https://www.vpngate.net/) 公开志愿者节点，由 GitHub Actions 每 3 小时自动刷新，使用 [erick-hj010/vpngate-auto-sub](https://github.com/erick-hj010/vpngate-auto-sub)（固定提交，MIT）生成。

- 订阅（Mihomo proxy-provider 格式）：`jp.yaml`
  - `https://raw.githubusercontent.com/yydxin/vpngate-jp-pool/main/jp.yaml`
  - CDN 镜像：`https://cdn.jsdelivr.net/gh/yydxin/vpngate-jp-pool@main/jp.yaml`
- 池规则：仅日本、仅 TCP OpenVPN、剔除 public-vpn 公共中继与机房标记备胎；刷新后干净节点少于 3 个则失败并保留旧池。
- 节点是公开志愿者出口（账号 `vpn`/`vpn`），须挂在前置代理后面用（`dialer-proxy`）；中国大陆直连 OpenVPN 会被干扰。
- 志愿者节点运营者能看到目标 IP，与任何 VPN 服务商相同。重要账号、密码、支付不要走这条线。
- 客户端内核须 ≥ Mihomo 1.19.34。
