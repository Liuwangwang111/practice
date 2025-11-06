# python 的优点：是 “优雅”、“明确”、“简单”，所以 Python 程序看上去总是简单易懂，初学者学 Python，不但入门容易，而且将来深入下去，可以编写那些非常非常复杂的程序。
# python的缺点：运行速度较慢，不适合编写对性能要求极高的程序，比如大型游戏、操作系统内核等。
# 缺点的原因：Python 是解释型语言，你的代码在执行时会一行一行地翻译成 CPU 能理解的机器码，这个翻译过程非常耗时，所以很慢。而 C 程序是运行前直接编译成 CPU 能执行的机器码，所以非常快
# 第二个缺点就是代码不能加密。如果要发布你的 Python 程序，实际上就是发布源代码，这一点跟 C 语言不同，C 语言不用发布源代码，只需要把编译后的机器码（也就是你在 Windows上常见的 xxx.exe 文件）发布出去。要从机器码反推出 C 代码是不可能的，所以，凡是编译型的语言，都没有这个问题，而解释型的语言，则必须把源码发布出去。

# python安装之修改环境变量：
# 1.在安装 Python 时（Mac mini），勾选“Add Python to PATH”选项，这样安装程序会自动将 Python 添加到系统的环境变量中。
# 2.如果已经安装了 Python，但没有勾选该选项，可以手动添加环境变量。具体步骤如下（苹果电脑）：
# 假设python安装在 /usr/local/bin/python3
# 打开终端，输入以下命令来编辑 shell 配置文件（根据你使用的 shell 类型选择相应的文件）：
# 对于 bash 用户，编辑 .bash_profile 文件：
# nano ~/.bash_profile
# 对于 zsh 用户，编辑 .zshrc 文件：
# nano ~/.zshrc
# 在文件末尾添加以下行，将 Python 的安装路径添加到 PATH 变量中：
# export PATH="/usr/local/bin:$PATH"
# 保存并关闭文件后，运行以下命令使更改生效：
# source ~/.bash_profile  # 对于 bash 用户
# source ~/.zshrc         # 对于 zsh 用户
# 3.验证 Python 是否成功添加到环境变量中。打开一个新的终端窗口，输入以下命令：
# python --version      # 或者 python3 --version

# 对于查看现在python在什么环境变量中，可以使用以下命令：
# which python          # 或者 which python3
# 系统环境变量中的不同 Python 安装路径
# 系统中安装了多个 Python 版本，比如：/usr/bin/python3.8、/usr/local/bin/python3.9
# 而当前命令行运行 python 时，使用的是某一个版本（比如 3.9），你想要切换到另一个版本（比如 3.12）：
# 可以通过修改 PATH 环境变量的顺序来实现。假设你想使用 /usr/bin/python3.8：
# 1.临时切换（仅当前终端会话有效）：C:\Users\you\AppData\Local\Programs\Python\Python312\python.exe
# 2. 修改环境变量 PATH 顺序（永久切换）：
# 打开系统环境变量设置界面，找到 PATH 变量，将 /usr/bin/python3.8 的路径放在 /usr/local/bin/python3.9 之前，保存更改。
# 这样，当你在命令行中运行 python 时，就会优先使用 /usr/bin/python3.8 版本。
# 注意：修改环境变量时要小心，确保路径正确，否则可能导致系统无法找到 Python 可执行文件。
# 具体操作步骤：1.找到你要使用的python可执行路径：which python
# 2.编辑你的 shell 配置文件（取决于 shell）：echo $SHELL（查看你属于什么shell）：bash：~/.bashrc 或 nano ~/.bash_profile或者zsh：nano ~/.zshrc
# 3.将 Python312 的 bin 目录优先放到 PATH 前：export PATH="/usr/local/python3.12/bin:$PATH"，$PATH 代表你当前所有的路径，系统会自动展开
#  /usr/local/bin:$PATH 意思是：把 /usr/local/bin 放在最前面，后面跟上所有原有的路径，这样系统就会优先搜索 /usr/local/bin 目录下的可执行文件
# 4.保存：source ~/.bashrc   # 或 source ~/.zshrc



# 在虚拟环境中切换 Python 版本：1.激活虚拟环境：source venv/bin/activate 2.激活后，你会看到命令行前面出现 (venv)：(venv) C:\myproject>
# vs cod中如果底部选择了虚拟环境，只要运行一次程序，就会自动激活虚拟环境

# print("hello world")
# print("The quick brown fox ","jumps over the lazy dog.") 输出The quick brown fox jumps over the lazy dog.
# print()会依次输出多个字符串，中间用空格隔开，最后输出一个换行符
# print("The quick brown fox ","jumps over the lazy dog.", sep='-', end='!!!')  # 输出The quick brown fox -jumps over the lazy dog.!!!
# sep参数指定多个字符串之间的分隔符，end参数指定输出的结尾字符
# print(100+200)  # 输出300
# print("100+200=",100+200)  # 输出100+200= 300



