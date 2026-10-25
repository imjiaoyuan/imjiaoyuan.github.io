---
title: Conda的安装及换源
date: 2024-03-14
---

做生信的话，conda 应该是必要的软件之一吧？

Conda 是适用于任何语言的软件包、依赖项和环境管理系统–包括 Python，R，Ruby，Lua，Scala，Java，JavaScript，C / C ++，FORTRAN 等

Conda 是在 Windows、macOS 和 Linux 上运行的开源软件包管理系统和环境管理系统。Conda 可以快速安装、运行和更新软件包及其依赖项。Conda 可以轻松地在本地计算机上的环境中创建，保存，加载和切换。它是为 Python 程序创建的，但可以打包和分发适用于任何语言的软件

Conda 作为软件包管理器，可以帮助您查找和安装软件包。如果您需要一个能够使用不同版本 Python 的软件包，则无需切换到其他环境管理器，因为 conda 也是环境管理器。仅需几个命令，您就可以设置一个完全独立的环境来运行不同版本的 Python，同时继续在正常环境中运行喜欢的 Python 版本

在默认配置下，conda 可以安装和管理来自 repo.anaconda.com 仓库的 7,500 多个软件包，该仓库由 Anaconda 生成，审查和维护

Conda 也可以与 Travis CI 和 AppVeyor 等持续集成系统结合使用，以提供对代码的频繁，自动化测试

所有版本的 Anaconda， Miniconda 和 Anaconda 存储库均包含 conda 软件包和环境管理器 。Conda 也被包含在 Anaconda Enterprise 中，该公司为 Python，R，Node.js，Java 和其他应用程序堆栈提供现场企业包和环境管理。Conda 还可以在社区频道 conda- forge 上获取 。当然，也可以在 PyPI 中获取 Conda，但是通过这种方法可能不是最新的。

使用下列命令来下载 conda

```bash
wget https://mirrors.tuna.tsinghua.edu.cn/anaconda/miniconda/Miniconda3-py38_4.12.0-Linux-x86_64.sh
```

Windows 安装包和其它的安装包也可以在清华源下载：

https://mirrors.tuna.tsinghua.edu.cn/#

![](/static/images/6b2bfee3.webp)

![](/static/images/2d447257.webp)

Windows 和 mac 下载后一路默认即可

如果 Linux 系统提示找不到命令“wget”，那么使用下列命令安装 wget

```bash
#Debian 系，如 Ubuntu、Debian、deepin、Linuxmint
sudo apt install wget

#CentOS 系，如 CentOS 7
sudo yum install wget

#Fedora 系统
sudo dnf install wget

#Arch 系，如 manjaro、Arch
sudo pacman -S wget
```

下载完成之后安装 conda（Linux）：

```bash
bash Miniconda3-py38_4.12.0-Linux-x86_64.sh
```

Linux 可能会遇到几个问题：

```bash
#需要阅读开源协议，一直按回车键即可
Welcome to Miniconda3 4.7.12

In order to continue the installation process, please review the license
agreement.
Please, press ENTER to continue
>>>
===================================
Miniconda End User License Agreement
```

```
#是否接受开源协议，输入 yes
do you accept the license terms? [yes|no] [no]
>>> Please answer 'yes' or 'no':'
>>>
```

```bash
#指定安装位置，按回车使用默认位置即可
## Miniconda3 will now be installed into this location:
## /root/miniconda3
##
## - Press ENTER to confirm the location
## - Press CTRL-C to abort the installation
## - Or specify a different location below
[/home/USER_NAME//miniconda3] >>>
```

```bash
#安装完成，是否进行初始化，输入 yes
installation finished. Do you wish the installer to initialize Miniconda3 by running conda init? [yes|no] [no]
>>> yes
```

然后就需要换源了，输入下列命令生成源文件（Windows、Linux 和 Mac）：

```bash
conda config --set show_channel_urls yes
```

然后编辑源文件，Windows 在 C:\Users\USER_NAME 目录直接用记事本打开.condarc 文件编辑（别问 USER_NAME 是什么！）

Linux 和 Mac 直接用 nano 打开：

```bash
nano ~/.condarc
```

粘贴以下内容：

```yaml
channels:
  - conda-forge
  - bioconda
  - defaults
show_channel_urls: true
default_channels:
  - https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main
  - https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/r
  - https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/msys2
custom_channels:
  conda-forge: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud
  msys2: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud
  bioconda: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud
  menpo: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud
  pytorch: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud
  pytorch-lts: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud
  simpleitk: https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud
auto_activate_base: false
```

然后 Ctrl+S 保存后 Ctrl+X 退出

再清理一下缓存（Windows 用 CMD）：

```bash
conda clan --all
```

就完成了~

关于换源的问题各大镜像站都有详细的介绍，只是源的设置不一样，可以参考清华源的文档

https://mirrors.tuna.tsinghua.edu.cn/help/anaconda/

我这里主要是加了 bioconda 和 conda-forge 配置，不然很多包搜不到，还加了一个

```
auto_activate_base: false
```

是为了防止终端启动时默认激活 base 环境，有时候会影响终端调用手动安装的软件和包。
