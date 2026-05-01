from datetime import datetime
from abc import ABC,abstractmethod
import logging
from logging.handlers import SMTPHandler,RotatingFileHandler
logger = logging.getLogger('bank')
logger.setLevel(logging.DEBUG)
FilE_handler = RotatingFileHandler(
    "xin.log",
    maxBytes=1024*1024,
    backupCount=5
)
FilE_handler.setLevel(logging.INFO)
audit_formatter = logging.Formatter(
'%(asctime)s | %(name)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'  
)
FilE_handler.setFormatter(audit_formatter)
console_handler= logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
mil_handler = SMTPHandler(
    mailhost=('smtp.qq.com',587),
    fromaddr='alert@bank.com',
    toaddrs=['engineer@back.com'],
    subject='【银行系统告警】生产环境异常'
 )
mil_handler.setLevel(logging.ERROR)
logger.addHandler(mil_handler)
logger.addHandler(FilE_handler)
logger.addHandler(console_handler)
class 取款类型毛病(Exception):
    def __init__(self, 原因,交易内容):
        self.原因    = 原因
        self.交易内容 = 交易内容
        super().__init__(f"原因：{原因}尝试取款：{交易内容}")
        logger.info(f"原因：{原因}尝试取款：{交易内容}")
class 存款类型有毛病(Exception):
    def __init__(self,原因 ,交易内容):
        self.原因 = 原因
        self.交易内容 = 交易内容
        super().__init__(f"具体原因:{原因},尝试存款:{交易内容}") 
        logger.info(f"具体原因:{原因},尝试存款:{交易内容}")
class 余额不足(Exception):
    def __init__(self,当前金额,尝试存储,原因):
        self.当前金额 = 当前金额
        self.尝试存储 = 尝试存储
        self.原因 = 原因
        super().__init__(f"账户可用{当前金额},尝试金额:{尝试存储}原因:{原因}")
        logger.info(f"账户可用{当前金额},尝试金额:{尝试存储}原因:{原因}")
class Account(ABC):
    @abstractmethod
    def 统一接口_type(self):
        pass
class 银行(Account):
    def __init__(self,名字,身份证,存款):
        if not isinstance(名字,str) or not 名字.strip():
            raise ValueError("名字不能为空")
        if not isinstance(身份证,(str,int)) :
            raise ValueError("身份证不能为空")
        if not isinstance(存款,(int,float)) or 存款<0:
            raise ValueError("存款必须是数字不能小于0")
        self.名字=名字
        self.身份证 = 身份证
        self._存款 = 存款
        self.时间 = datetime.now ()
        
        logger.info(f"开户成功 |名字:{self.名字} 身份证:{self.身份证} 存款:{self._存款}")
    def deposit(self,存钱):
        if not isinstance(存钱,(int,float)):
            raise 存款类型有毛病("必须是数字",存钱)
        if 存钱 < 0:    
            raise 存款类型有毛病("不能存负值",存钱)
        self._存款 += 存钱
        logger.info(f"名字：{self.名字}存钱{存钱}元")
        return self._存款
    def withdraw(self,取钱):
        if not isinstance(取钱,(int,float)):
            raise 取款类型毛病("必须是数字",取钱)
        if 取钱 < 0:    
            raise 取款类型毛病("不能存负值",取钱)
        if self._存款< 取钱:
            raise 余额不足(self._存款,取钱,"账户存款不够") 
        self._存款 -= 取钱
        logger.info(f"名字：{self.名字}取钱{取钱}元")
        return self._存款  
    def 转账(self,收款人,金额):
        if 金额 <=  0 :
            raise 存款类型有毛病("转账金额必须大于0", 金额)
        if not isinstance(收款人,银行):
            raise 存款类型有毛病("收款人不是有效账户",收款人)
        if not isinstance(金额,(int,float)):
            raise 存款类型有毛病("不是数字","转账")
        原始存款 = self._存款
        try:
            self.withdraw(金额)
            收款人.deposit(金额)
        except Exception as e:
            try:
                self._存款=原始存款
                logger.warning("已退款")
            except Exception as e2:
                logger.critical("退款失败")
                raise Exception from e2
            raise ValueError("转账失败") from e
        else:logger.info(f"{self}已支付{金额}给{收款人}")
    @property
    def 存款(self):
        return self._存款
    def __repr__(self):
        return f"名字:{self.名字},身份证号:{self.身份证}余额:{self.存款}"
    def 统一接口_type(self):
        return "普通账户"

class 坏账户(银行):
    def deposit(self, 存钱):
        raise RuntimeError("收款系统故障，存款接口炸了")
    
class 储蓄账户(银行):
    def __init__(self, 名字, 身份证, 存款,利率=0.5):
        super().__init__(名字, 身份证, 存款)
        self.利率 = 利率
    def 计算利息(self):
        利息 =  self._存款 * self.利率
        return 利息
    def withdraw(self,取钱):
        利息 =  self._存款 * self.利率 
        self._存款 += 利息
        print(f"利息:{利息},总余额:{self._存款},已提取:{取钱}")
        return super().withdraw(取钱)
    def 统一接口_type(self):
        return "储蓄账户"
class 信用卡账户(银行):
    def __init__(self, 名字, 身份证,存款,透支额度=5000):
        super().__init__(名字, 身份证,存款)   
        self.透支额度 = 透支额度
    def withdraw(self, 取钱):
        余额 = self._存款 +self.透支额度
        if 余额 < 取钱:
            raise 余额不足(余额,取钱,"余额不足") 
        if not isinstance(取钱,(int,float)):
            raise 取款类型毛病("必须是数字","取钱")
        self._存款 -= 取钱
        logger.info(f"账户余额:{self._存款}信用卡余额:{self.透支额度}已提取：{取钱}")
        return self._存款    
    def 统一接口_type(self):
        return "信用卡账户"
    def __repr__(self):
        已透支 = max(0,-self._存款)
        剩余额度 = self.透支额度-已透支
        return f"[信用卡]{self.名字},真实存款:{self._存款},已透支:{已透支},剩余额度:{剩余额度}"
def 选功能():
    数据库= {}
    数据库["覃子昊"]=银行("覃子昊",431224200205015417,3131313131313131313)
    while True:
        print("=== 万盛银行前台 ===")
        print("1.开户 2.存款 3.取款 4.转账 5.查余额 6.下班")
        指令 = input("请输入你的业务：").strip()
        if 指令 == ("1"):
            print("=== 开户 ===")
            名字 = input("请输入名字：")
            身份证 = input("请输入身份证号：")
            存款金额 = (input("请输入存款金额："))
            try:
                存款金额=float(存款金额)
                acc1=银行(名字,身份证,存款金额)
                数据库[名字] = acc1
            except ValueError as e:
                print(e,"必须是整数")
                continue
            except 存款类型有毛病 as e2:
                print(e2)
            print("开户成功")
            
        elif 指令 ==("2"):
            print("=== 存款 ===")
            存款人 = input("请输入存款人的名字:")
            if 存款人 not in 数据库:
                print("查无此人")
                continue 
            金额 = input("请输入存款金额:")
            try:
                存入 = float(金额)
                数据库[存款人].deposit(存入)
            except ValueError as e:
                print("存款失败")
            
        elif 指令 == ("3"):
            print("=== 取款 ===")
            取款人  = input("请输入取款人姓名:")
            if 取款人 not in 数据库:
                print("查无此人")
                continue
            取款金额 = input("请输入取款金额:")
            try:
                取钱金额 = float(取款金额)
                数据库[取款人].withdraw(取钱金额)
            except ValueError as e:
                print("取款失败")
            except 取款类型毛病 as e2:
                print(e2)
            except 余额不足 as e3:
                print(e3)
        elif 指令 == "4":
            print("=== 转账 ===")
            付款人 = input("请输入付款人姓名:")
            if 付款人 not in 数据库:
                print("查无此人")
                continue
            收款人 = input("请输入收款人姓名")
            if 收款人 not in 数据库:
                print("查无此人")
                continue
            转账金额 = input("请输入转账金额")
            try:
                转账 = float(转账金额)
                数据库[付款人].转账(数据库[收款人],转账)
            except ValueError as e:
                print("转账失败")
            except 存款类型有毛病 as e:
                print(e)
            except 余额不足 as e2:
                print(e2)     
        elif 指令 == "5":
            print("=== 查余额 ===") 
            查询余额 = input("查询余额名字:")
            if 查询余额 not in 数据库:
                print("查无此人")
                continue
            print(数据库[查询余额])
        elif 指令  == "6":
            print("系统下班")
            break
        else:
            print("没有这个选项,请重新选择")
if __name__== "__main__":
    选功能()

    
                
        