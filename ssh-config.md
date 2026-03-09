# SSH 密钥配置指南

## 🔑 生成的 SSH 密钥对

### 私钥（保密！不要分享）
- **路径**：`/root/.openclaw/workspace/daily-schedule/id_ed25519`
- **权限**：600（仅所有者可读写）
- **内容**：以 `-----BEGIN OPENSSH PRIVATE KEY-----` 开头

### 公钥（添加到 GitHub）
```
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDo7Z4zsKOynn7oSFU9y/h737OB8fv6/EmgfuwHR2Nsc openclaw@daily-schedule
```

## 📋 在 GitHub 添加 SSH 密钥的步骤

1. **登录 GitHub**：访问 https://github.com/settings/keys
2. **点击 "New SSH key"**
3. **填写信息**：
   - **Title**：`OpenClaw Daily Schedule`（或你喜欢的名称）
   - **Key type**：保持默认（Authentication Key）
   - **Key**：粘贴上面的公钥内容
4. **点击 "Add SSH key"**

## 🔧 本地 Git 配置

我已经在项目中配置了使用这个 SSH 密钥。相关配置：

```bash
# Git 用户配置
git config user.name "oheven"
git config user.email "3995530+oheven@users.noreply.github.com"

# SSH 配置
git config core.sshCommand "ssh -i ~/.openclaw/workspace/daily-schedule/id_ed25519 -o IdentitiesOnly=yes"
```

## 🚀 推送代码到 GitHub

### 选项1：推送到新私有仓库
```bash
# 1. 在 GitHub 网页创建私有仓库 "daily-schedule"
# 2. 执行以下命令：
cd ~/.openclaw/workspace/daily-schedule
git remote add origin git@github.com:oheven/daily-schedule.git
git push -u origin master
```

### 选项2：推送到现有仓库
```bash
# 例如推送到 springboot-demo 的 daily-schedule 分支
cd ~/.openclaw/workspace/daily-schedule
git remote add origin git@github.com:oheven/springboot-demo.git
git checkout -b daily-schedule
git push -u origin daily-schedule
```

## ⚠️ 安全注意事项

1. **私钥保密**：不要分享 `id_ed25519` 文件
2. **权限设置**：确保私钥文件权限为 600
3. **定期更新**：建议每6-12个月更换密钥
4. **访问控制**：这个密钥只能访问你授权的仓库

## 🔍 测试 SSH 连接

添加公钥到 GitHub 后，测试连接：
```bash
ssh -T git@github.com -i ~/.openclaw/workspace/daily-schedule/id_ed25519
```

应该看到：
```
Hi oheven! You've successfully authenticated, but GitHub does not provide shell access.
```

## 📁 项目文件清单

已创建的文件：
- `id_ed25519` - SSH 私钥（保密）
- `id_ed25519.pub` - SSH 公钥（添加到 GitHub）
- `ssh-config.md` - 本配置指南
- 完整的每日日程系统文件

## 🆘 遇到问题？

1. **权限被拒**：检查公钥是否正确添加到 GitHub
2. **连接超时**：检查网络和防火墙设置
3. **认证失败**：确认私钥文件权限为 600
4. **仓库不存在**：先在 GitHub 创建仓库

---

**下一步**：请将上面的公钥添加到你的 GitHub 账户，然后告诉我你想要使用的仓库名称，我来配置推送。🚀