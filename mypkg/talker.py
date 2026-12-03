import rclpy                     #ROS 2のクライアントのためのライブラリ
from rclpy.node import Node      #ノードを実装するためのNodeクラス（クラスは第10回で）
from std_msgs.msg import Int16   #通信の型（16ビットの符号付き整数）


def cb():               #タイマーで定期的に呼ばれるコールバック関数
    global n            #関数を抜けてもnがリセットされないようにしている
    msg = Int16()       #メッセージの「オブジェクト」
    msg.data = n        #msgの持つdataにnを入れる
    pub.publish(msg)    #pubの持つpublishでメッセージ送信（パブリッシュ）
    n += 1

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16
#変更: ここにあったrclpy.init()、node = ...、pub = ...、n = 0の4行は消す

class Talker(Node):                #変更: Nodeクラスを継承したクラスを作成
    def __init__(self):            #オブジェクトができたときに呼ばれる
        super().__init__("talker") #Nodeのオブジェクトとしての初期化
        self.pub = self.create_publisher(Int16, "countup", 10)
        self.create_timer(0.5, self.cb)
        self.n = 0


    def cb(self):             #変更: コールバックをメソッドに（classの中に書く）
        msg = Int16()
        msg.data = self.n     #変更: 属性には必ずselfをつける
        self.pub.publish(msg) #変更
        self.n += 1           #変更: global nは不要


def main():
    rclpy.init()              #変更: ここで初期化
    node = Talker()           #変更: Talkerのオブジェクトを作成
    rclpy.spin(node)          #あとは__init__が呼ばれてすべてが動き出す

