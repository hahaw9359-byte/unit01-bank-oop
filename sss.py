
# 实验B：不炸的  
class 银行B:
    def __init__(self, 初始钱):
        self.__余额 = 初始钱  # 这一行不炸
    
    @property
    def 余额(self):
        return self.__余额


b = 银行B(1000)
print(f"没炸，余额是: {b.余额}")
b.余额= 500
print
