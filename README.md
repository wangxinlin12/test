# 实验室系统监控

## 运行方法

1. 安装依赖
   ```bash
   pip install -r requirements.txt
   ```
2. 运行脚本
   ```bash
   python monitor.py
   ```
3. 日志将写入 `logs/system_stats.txt`

## Git 初始化与分支

```bash
git init --initial-branch=master
git add .
git commit -m "Initial commit"
git checkout -b dev-yourname
```

如果要推送到 Gitee/GitHub，请先创建远程仓库，再执行：

```bash
git remote add origin <your-repo-url>
git push -u origin master
git push -u origin dev-yourname
```
