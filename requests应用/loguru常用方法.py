# loguru  是一个专门用来记录日志的三方库，对比内置的logging来说，使用更加的简单
# 下载： pip install loguru

import os, time
from loguru import logger

# os模块，是python的内置模块，主要是用来做路径处理的
# time模块，是python的内置模块，主要是用来做时间处理的

# 设置一个保存文件的路径
# os.path.join是对前后两个参数进行路径拼接
# os.path.curdir 是获取当前py文件的路径
log_file_name = os.path.join(os.path.curdir, f'{str(int(time.time() * 1000)) }.log')
print(os.path.curdir)  # cur=current dir=directory
print(f'{str(int(time.time() * 1000))}.log')
print(os.path.join(os.path.curdir, f'{str(int(time.time() * 1000))}.log'))
# logger是日志记录器，add方法是将本次程序 执行过程中所有的日志内容添加到文件内
logger.add(log_file_name)



# 调试信息 debug
logger.debug('调试信息')
# 普通信息 info
logger.info('普通信息')
# 警告信息 warning
logger.warning('警告信息')
# 错误信息 error
logger.error('错误信息')
