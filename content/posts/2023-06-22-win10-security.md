---
title: 细讲 Win10 的安全与优化
date: 2023-06-22
---

## 注册表

按住 win+R，输入`regedit`打开注册表

> 任务栏缩略图显示速度优化

`HKEY_CURRENT_USER\Control Panel\Mouse` ，修改`MouseHoverTime`的`数值数据`为`100`

> 菜单运行速度优化

`HKEY_CURRENT_USER\Control Panel\Desktop` ，修改`MenuShowDelay`的`数值数据`为`200`

> 护眼色设置

`HKEY_CURRENT_USER\Control Panel\Colors` ，修改其`windows 数值`为：`豆沙绿：202 234 206 或：199 237 204；黄：255 38 221`

`HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\ Themes\DefaultColors\Standard` ，修改其`window 数值`为`十六进制`的：`caeace`

> 结束任务，减少关闭服务时的等待时间

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control`，修改

`WaitToKillServiceTimeOut`的`数值数据`为`1000`

> 去除发送到桌面图标上的快捷方式字样

`HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer`，在右侧窗格`新建`或修改名为`link`的二进制值，并将其值设置为`00 00 00 00`

> 禁用 Windows 应用商店后台静默安装软件

`HKEY_LOCAL_MACHINE\SOFTWARE\Policies\Microsoft\Windows`左侧新建`CloudContent`子项，右侧新建`DisableWindowsConsumerFeatures`的`DWORD（32 位）值`，并`数值数据`设置为`1`

> 设置隐私里面关闭所有同步数据选项

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\`下列各子项的 start 属性都修改为`3`：

`CDPSvc、CDPUserSvc、CDPUserSvc_随机数字、OneSyncSvc、OneSyncSvc_随机数字、UserDataSvc、UserDataSvc_随机数字`

## Windows Defender 技巧

按住 win+R，输入`gpedit.msc`打开组策略编辑器

> 拦截广告

`HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows Defender`右击`Windows Defender`，新建名为为`MpEngine`的项  在其右边空白处右击，新建`DWORD（32 位）值`为`MpEnablePus`  将数值数据改为`1`

> 取代杀软

打开组策略：`计算机配置-管理模板-Windows 组件-Windows Defender 防病毒程序-MAPS→加入 Microsoft MAPS`改为`已启用`，并把左下方的`加入 Microsoft MAPS`的级别调节到`高级别 MAPS''MPEngine→选择云保护级别`改为`已启用`，再把`选择云组织级别`更改成`高阻止级别`

> 关闭自动扫描

`HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\WindowsNT\CurrentVersion\Schedule\Maintenance`，在其右边空白处右击，新建`DWORD（32 位）值`为`MaintenanceDisabled`，将其`数值数据`改为`1`

> 自动扫描 U 盘

`计算机配置→管理模板→Windows 组件→Windows Defender 防病毒程序→扫描→扫描可移动驱动器`改为`已启用`，或：`HKEY_LOCAL_MACHINE\Software\Policies\Microsoft\Windows Defender`右击`Windows Defender`，新建名为`Scan`的项，在其右边空白处右击，新建`DWORD（32 位）值`为`DisableRemovableDriveScanning` 将其`数值数据`设置为`0`

## 组策略

> 上网浏览更高效

`计算机配置→管理模板→Windows 组件→Internet explorer 子项→阻止绕过 SmartScreen 筛选器警告`改为`已禁用`

> 不让用户占位不干活

`计算机配置→Windows 设置→安全设置→本地策略→安全选项→网络安全：在超过登录时间后强制注销`改为`已启用`

> 加固系统注册表

`计算机配置→windows 设置→安全设置→本地策略→安全选项`，删除`网络访问：可远程访问的注册表路径`和`网络访问：可远程访问的注册表路径和子路径`的注册表路径

> 不让用户恶意 ping 我

`计算机配置→Windows 设置→安全设置→高级安全 Windows 防火墙→高级安全 Windows 防火墙—本地组策略对象→入站规则→新规则→自定义→所有程序→ICMPv4→阻止连接选项→名称`：禁止 ping 本机，描述：一切皆有可能！（名称、描述可自定）

> 禁止自动运行 阻止病毒传播

关闭自动播放：`计算机配置→管理模板→Windows 组件→自动播放策略`，双击`关闭自动播放`，点选`已启用`，再选择选项中的`所有驱动器`→`确定`

关闭自动运行：在同一位置双击设置`自动运行的默认行为`，选择`已启用`，在选项中选择`不执行任何自动运行命令`，确定

> 关机时强制关闭程序

`计算机配置→管理模板→系统→关机选项→关闭会阻止或取消关机的应用程序的自动终止功能`选择`已禁用`

`用户配置→管理模板→网络→网络连接→删除所有用户远程访问连接`选择`已启用`

> 让媒体播放更畅快

`用户配置→管理模板→Windows 组件→WindowsMediaPlayer→播放→允许运行屏幕保护程`选择`已禁用`

> 关闭 window10 程序兼容性助手

`用户配置→管理模板→Windows 组件→应用程序兼容性→关闭程序兼容性助理→已启用`

`禁用 Program Compatibility Assistant Service 服务`

> Edge 与 Internet Explorer 收藏夹同步

`计算机配置→管理模板→Windows 组件→Microsoft Edge→使收藏夹在 Internet Explorer 之间保持同步`选择`已启用`

> 保留 Windows defender，只解决 CPU 占用和内存占用高

`计算机配置→管理模板→Windows 组件→Windows Defender 防病毒程序`

`实时保护→不论何时启动实时保护，都会启动进程扫描`选择`已禁用`

`扫描`以下几项全部设置成→已禁用：

`（1）指定每天进行快速扫描的时间间隔`

`（2）仅当计算机处于打开但未使用状态才启动计划扫描`

`（3）指定每天进行快速扫描的时间`

`（4）指定每天的不同时间运行计划扫描`

`指定每周的不同时间运行计划扫描 →从不`选择`已启用`

`指定扫描期间 CPU 收益率的最大百分比`选择`已启用`
`指定扫描期间 CPU 收益率的最大百分比`为`10`

`配置计划扫描的低 CPU 优先级`选择`已启用`

## 防范勒索病毒

运行 输入`dcomcnfg`，在`计算机选项`右边，右键单击`我的电脑`，选择`属性`，默认属性，去掉`在此计算机上启用分布式 COM`前的勾，默认协议，选中`面向连接的 TCP/IP`，单击移除按钮，确认

> 关闭 135、137、138 端口

在`网络邻居`上点右键选`属性`，在新建好的连接上点右键选`属性`再选择`网络选项卡`，去掉`Microsoft 网络的文件和打印机共享`，以及`Microsoft 网络客户端`的复选框

> 关闭 139 端口

`139`端口是`NetBIOSSession`端口，用于文件和打印共享，关闭 139 的方法是：`网络和共享中心→本地连接→Internet 协议 (TCP/IP) 属性，进入高级 TCP/IP 设置→WINS 设置→禁用 TCP/IP 的 NETBIOS` ，打勾

> 关闭 445 端口

注册表定位到

`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\NetBT\Parameters`，新建名为`SMBDeviceEnabled`的`DWORD 值`，并将其设置为`0`

> 开启系统防火墙

利用系统防火墙高级设置阻止向`445`端口进行连接

`高级设置→入站规则→新建规则→端口→特定本地端口`，输入`445`→`选择阻止连接→配置文件全选→名称`，可以任意输入，完成

## 性能优化

> 关闭家庭组：减少硬盘和 CPU 处于高负荷状态

`控制面板—家庭组—离开家庭组`（更改高级共享设置里的都关了）

禁用服务：`HomeGroup Listener`和`HomeGroup Provider`

> 设置好 Superfetch 服务：避免 Win10 对硬盘的频繁访问

服务 Superfetch→启动类型→自动（延迟启动或禁用）

> 开启或关闭休眠：管理员身份运行 CMD，输入  （关闭可以大大节省空间）

| 1
2
3
4
5 | #开启
powercfg -h on

#关闭
powercfg -h off |
| --- | --- |

> 关闭 IPV6 服务（如果您的网络运营商不分配 IPV6 地址，可以将其关闭）

`服务→IPHelper→禁用`

> 畅玩 Win10

`系统属性→高级→性能→设置→自定义`，勾选`平滑滚动列表框`、`平滑字体边缘`、`显示缩略图`、`关闭淡出淡入效果`

`设置→个性化→颜色`，禁用使开始、任务栏和操作中心的透明效果和显示开始菜单、任务栏和操作中心的颜色

> 手动清理组件存储为 Win10 系统瘦身

管理员身份运行 CMD，输入

| 1 | dism.exe /Online /Cleanup-Image /AnalyzeComponentStore |
| --- | --- |

如果推荐使用组件存储清理提示为是，则继续输入

| 1 | dism.exe /online /Cleanup-Image /StartComponentCleanup |
| --- | --- |

> 优化轻松使用设置中心

描述：提高系统运行速度

操作：`控制面板→轻松使用设置中心→使计算机易于查看`勾选`关闭所有不必要的动画`（如果可能）

> 去除系统对文件程序操作等的历史记录

描述：提高系统运行效率

（1）`用户配置→管理模板→"开始"菜单和任务栏→不保留最近打开的历史`改为`启用`

（2）`用户配置→管理模板→"开始"菜单和任务栏→退出系统时清除最近打开的文档的历史`改为`启用`

（3）`用户配置→管理模板→Windows 组件→文件资源管理器→在 Windows 资源管理器搜索框中关闭最近搜索条目的显示`改为`启用`

> 关闭自动播放、远程协助等

描述：提高系统运行速度

（1）`控制面板→声音→通信选项卡`，勾选`不执行任何操作`

（2）`控制面板→自动播放`，取消勾选`为所有媒体和设备使用自动播放`

（3）`计算机属性→远程设置`，关闭远程协助

> 可以关闭的服务：

`Application LayerGateway Service`：为 Internet 连接共享，则可将其禁止

`Bluetooth Handsfree Service`：没有蓝牙的用户可以关闭

禁用`Diagnostic Policy Service`、`Diagnostic Service Host`、`Diagnostic System Host`和`Connected User Experiences and Telemetry`

`Fax`：利用计算机或网络上的可用传真资源发送和接收传真

`Performance Logs & Alerts`：性能日志和警报根据预配置的计划参数从本地或远程计算机收集性能数据，然后将该数据写入日志或触发警报如果停止此服务，将不收集性能信息如果禁用此服务，则明确依赖它的所有服务将无法启动

`Print Spooler`：将文件加载到内存中以便稍后打印，如果没装打印机，可以禁止该服务

`RemoteRegistry`：使远程用户能修改此计算机上的注册表设置如果此服务被终止，只有此计算机上的用户才能修改注册表如果此服务被禁用，任何依赖它的服务将无法启动

`SSDP Discovery`：启动家庭网络上的 upnp 设备自动发现具有 upnp 的设备还不多

`Smart Card`：管理计算机对智能卡的读取访问基本上用不上，没有安装 UPS 的用户可以禁用

`TCP/IP NetBIOS Helper`NetBIOS：为了防止被远程计算机搜索数据，一定要禁止它

`Windows Search`：会在后台偷偷查户口

`Workstation`：创建和维护到远程服务的客户端网络连接如果服务停止
