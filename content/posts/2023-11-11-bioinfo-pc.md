---
title: 作为一个“生信人”，我的电脑是什么样的？
date: 2023-11-11
---

之前有一位师兄私信说让我写写适合生信人的电脑配置，但这方面我并没有过深入的了解，后面了解了之后再写吧。不过转念一想，似乎可以介绍下我的电脑，作为一个简单的参考。

我的是扬天 V14 锐龙版 2021 轻薄本，大概的配置如下：

![](/static/images/ca2b74c6.webp)

别问我为什么买这个，所谓年少无知...当初被卖电脑的坑了，8GB 内存显然是不够的，于是我自己加了一个 8GB 的内存条，算是够用了。系统用的是 Windows10 2021 LTSC 版本

![](/static/images/e7738ad8.webp)

这自然毋庸置疑，依我看来，Windows10 目前还是比 Windows11 好不止一个档次。

软件方面，QQ 微信、office 三件套自然是少不了的，微信用的是很久以前的旧版本（新版本 bug 多，而且很多没用的东西），除了偶尔提示更新，其它没有什么问题。

![](/static/images/90eefcb3.webp)

QQ 用的是新构架的 NT 版本，确实比旧版本好用点，只不过...由于基于 Electron，可以说是电脑上又多了一个浏览器...

![](/static/images/1304791f.webp)

由于课题组平时都用企业微信，那我自然也需要下载一个企业微信，不过企业微信似乎要比微信 QQ 好用很多，依旧是使用第一次安装的版本，后面提示更新直接无视。

![](/static/images/bfb23079.webp)

office 三件套使用的是 2019 版本，之前用 2016，但每次清理注册表之后都会自动重装，很烦。

![](/static/images/e156108a.webp)

除了腾讯系和微软系的外，电脑上必不可少的就是浏览器了，浏览器我使用的是 chrome 119.0.6045.106 版本，并且没有更新组件，最新版的 chrome 界面已经是亚克力风格...跟 Windows11 一样难评，看着不错，用起来心态炸裂。

![](/static/images/0ad2b83e.webp)

学习工作之余，自然需要听听音乐来陶冶一下情操，我用 spotify 听歌，淘宝 11.5 两个月会员随便听随便下载，这不比国内某某音乐香？关键是音乐还很全。

![](/static/images/611422ba.webp)

除了以上一些日常的软件外，关于生信与开发的软件有哪些呢？

首先一个称手的文本编辑器是必要的，毕竟自带记事本打开几 MB 的文件都可能会卡，更别提几百 MB 乃至几 GB 的序列文件了，于是 Notepad++有话讲了！打开 363MB 的水稻基因组 DNA 序列那是眼睛都不眨一下，打开 2.15GB 的黑麦草基因组 DNA 序列也只需要眨一下眼睛~

![](/static/images/6c2ea6ef.webp)

另一个必要的软件便是 TBtools，陈程杰老师开发的工具箱，相信知道的同学是知道的，整合了上百个常用生信插件，极大提高工作学习效率。

![](/static/images/29968660.webp)

当然，做生信也不能纯用 TBtools 吧？想起师兄跟我说不要老是用 TBtools 作图...

那么一个完美的开发环境也是必要的了，我使用的是 WSL2+VScode，关于 WSL2 这个神器我已经说过很多次，参考《[WSL 第二代——当今最好的 Linux 发行版？](http://mp.weixin.qq.com/s?__biz=Mzg4NTgyMTAzNQ==&mid=2247485419&idx=1&sn=17c2c0da8122ee0e46ffb2445bfdaf9b&chksm=cfa25ceff8d5d5f95e02a0fc38281ba9093687746599c5f46cecd5e92339d808601ebdaee3c4&scene=21#wechat_redirect)》我安装的是 Arch，滚动更新非常香，时刻保持软件最新，当然，不建议用于生产环境，否则一不小心就可能崩掉。

我在 WSL2 上主要写 Python、R，一些用于超算的 bash 脚本也会在 WSL2 先测试一下，配合 VScode 开发实在太香。

![](/static/images/2cb54476.webp)

关于 R 和 Python 的版本及包的管理问题，我一律使用 conda 解决，conda 既可以在虚拟环境安装指定版本，方便切换，还能安装 R 包、Python 第三方库和生信工具，不用它简直天理难容！想起之前学 R，因为版本问题包总是安装不上，简直头大...一切交给 conda 来解决。

除此之外，我的博客和实验室的主页也是在 WSL 内进行开发和运营的，毕竟 VScode 写 markdown 也很不错。

![](/static/images/3e30a836.webp)

以上便是我主要使用的一些软件，如果有运算量很大的分析怎么办？

这里就要感谢成都理工大学对学生的支持，超算除了不能外部 ssh 之外其他都很好，我的 RNA-seq 就在上面跑，写好 bash 脚本挂在后台该干嘛干嘛~

![](/static/images/3e2e3edf.webp)

哦，还有一点，管理员老师一直不给多分配额![](/static/images/668165e1.webp)

![](/static/images/022d0bc0.webp)

还有一些其他的小软件，由于 LTSC 版本很多软件不自带，那就只能“被迫”自己安装，毕竟自带的也不怎么好使，比如视频与音乐播放器我用 VLC，内存小速度快，更是号称支持世界上已知的所有媒体格式，这能不用？

![](/static/images/7b03def2.webp)

平时写一些记事、日记等，用 obsidian，毕竟 markdown 工作流实在强的离谱，何况还有那么多插件。

![](/static/images/5de35fef.webp)

写博客自然有图片问题，pislist 自然需要一个，作为 picgo 的加强版，实在太好用了，不过扩展依赖 Nodejs 还是个缺点。

![](/static/images/35f1d9d5.webp)

有的时候遇到问题我们要 Google 一下（如果想看广告可以用百度），那么科学上网工具也是需要的，Clash...就不用（不敢）说太多，懂的都懂。

![](/static/images/7c9bb019.webp)

有的时候要给一些师兄师姐或者同学解决一些电脑问题，那么向日葵就得安装一个。

![](/static/images/b7ac7c85.webp)

虽然这个软件我不怎么喜欢...

![](/static/images/780bf779.webp)

有时候也需要连接服务器，比如更新 ChatGPT 学术版，那么 ssh 连接工具也得安装一个，Xshell 虽是商业软件，但似乎吃相也不难看，也是很好用。

![](/static/images/5536e1ab.webp)

大学生了，pdf 格式怕是天天见，一个好用的 pdf 阅读器自然必不可少，虽然 Edge 吹自己很好用，但实际上也就那样，主要是 Edge 实在“难看”...

我用 Sumatra PDF，开源免费内存小无广告，打开速度极快，不用他用谁？收藏、批注这些功能也依旧一个不少。

![](/static/images/8c7d1e4d.webp)

基本也就这些了，前面说到了 Edge，差点把这哥们忘了，微软为了推广 Edge 实在煞费苦心，现在 Edge 已经深度绑定在 Windows 里，尤其 Windows11，但是！那又如何？秉持着不一定不留着没用的软件，但一定不留着垃圾软件的原则，我还是强行把 Edge 删掉了，过程实在艰辛，都是泪，不提也罢，想看的同学参考《[彻底卸载 Edge 浏览器！](http://mp.weixin.qq.com/s?__biz=Mzg4NTgyMTAzNQ==&mid=2247485157&idx=1&sn=050d177aaca5d02a5e6d5c3609aff1f5&chksm=cfa25de1f8d5d4f7ead8828aeb101342589558382c242bcd52badaaf7414f9f06bfc883e4741&scene=21#wechat_redirect)》。

此外，还有一些便携式软件放在 D 盘，大家看看看看就行，除了截图工具 Snipaste 之外其他的也不怎么常用，Snipaste 之前介绍过了，参考《[极度舒适！Windows 自带工具满足你的小需求~](http://mp.weixin.qq.com/s?__biz=Mzg4NTgyMTAzNQ==&mid=2247483821&idx=1&sn=b3b46650c9e5c6c1d73694ef815913ed&chksm=cfa25aa9f8d5d3bfaa829ac04f421c73d5be83d1705082a866314a0f6be3b53d9f46f2f36e12&scene=21#wechat_redirect)》

同样，秉持着麻烦我一人，方便更多人的原则，前面提到的软件的下载地址我也列在这里：

VLC：https://www.videolan.org/vlc/

SumatraPDF：https://www.sumatrapdfreader.org/free-pdf-reader

VScode：https://code.visualstudio.com/

Xshell：https://www.xshell.com/zh/free-for-home-school/

TBtools：https://tbtools.cowtransfer.com/s/ee62fed4375142

Notepad++：https://sourceforge.net/projects/notepadplusplus.mirror/files/

piclist：https://piclist.cn/

向日葵：https://sunlogin.oray.com/

chrome 去更新：https://chrome.noki.eu.org/

Windows/Office：https://hellowindows.cn/

微信修改版：https://www.423down.com/8718.html

其它一些不太方便的就不列了~

要问电脑配置够不够？对我而言足够了，毕竟上面占用最大的 WSL2 我也是分配了 2GB，干活的时候内存占用日常也就在 50%~70%，搞定不了的就上超算。

![](/static/images/25b4afab.webp)

这得益于这些软件多半都是开源软件，我用软件的原则是优先开源软件、不行就用国外/知名商业软件、尽量不用/不安装国内商业软件，大部分的开源软件都是免费自由、无广告、占用小、不会搞那么多没用的东西，这与国内一些软件形成了鲜明的对比。
