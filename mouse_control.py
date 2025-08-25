import pyautogui
import time
import threading

class MouseController:
    def __init__(self):
        self.running = False
        self.scroll_speed = 10  # 默认滚动速度
        self.scroll_direction = 1  # 1表示向上滚动，-1表示向下滚动
        self.scroll_interval = 0.1  # 滚动间隔时间（秒）
        self.scroll_thread = None
        
        # 禁用PyAutoGUI的安全功能警告（在执行大量鼠标移动时）
        pyautogui.FAILSAFE = False
    
    def set_scroll_speed(self, speed):
        """设置滚动速度，速度值越大，滚动越快"""
        self.scroll_speed = max(1, min(speed, 100))  # 限制速度在1-100之间
        print(f"滚动速度已设置为: {self.scroll_speed}")
    
    def set_scroll_direction(self, direction):
        """设置滚动方向，1表示向上，-1表示向下"""
        self.scroll_direction = 1 if direction > 0 else -1
        print(f"滚动方向已设置为: {'向上' if self.scroll_direction == 1 else '向下'}")
    
    def set_scroll_interval(self, interval):
        """设置滚动间隔，间隔越小，滚动越快"""
        self.scroll_interval = max(0.01, min(interval, 1.0))  # 限制间隔在0.01-1.0秒之间
        print(f"滚动间隔已设置为: {self.scroll_interval}秒")
    
    def _scroll_task(self):
        """滚动任务的内部方法"""
        while self.running:
            pyautogui.scroll(self.scroll_speed * self.scroll_direction)
            time.sleep(self.scroll_interval)
    
    def start_scrolling(self):
        """开始自动滚动"""
        if not self.running:
            self.running = True
            self.scroll_thread = threading.Thread(target=self._scroll_task)
            self.scroll_thread.daemon = True
            self.scroll_thread.start()
            print(f"开始自动滚动: {'向上' if self.scroll_direction == 1 else '向下'}，速度: {self.scroll_speed}")
        else:
            print("滚动已经在运行中")
    
    def stop_scrolling(self):
        """停止自动滚动"""
        if self.running:
            self.running = False
            if self.scroll_thread:
                self.scroll_thread.join(timeout=1.0)  # 等待线程结束
            print("已停止自动滚动")
        else:
            print("滚动未运行")
    
    def scroll_up(self, amount=10):
        """向上滚动一次"""
        pyautogui.scroll(amount)
    
    def scroll_down(self, amount=10):
        """向下滚动一次"""
        pyautogui.scroll(-amount)


def main():
    # 创建鼠标控制器实例
    controller = MouseController()
    
    print("鼠标控制程序启动")
    print("命令列表:")
    print("1. 开始向上滚动")
    print("2. 开始向下滚动")
    print("3. 停止滚动")
    print("4. 设置滚动速度")
    print("5. 设置滚动间隔")
    print("q. 退出程序")
    
    try:
        while True:
            command = input("请输入命令: ").strip().lower()
            
            if command == '1':
                controller.set_scroll_direction(1)
                controller.start_scrolling()
            elif command == '2':
                controller.set_scroll_direction(-1)
                controller.start_scrolling()
            elif command == '3':
                controller.stop_scrolling()
            elif command == '4':
                try:
                    speed = int(input("请输入滚动速度 (1-100): "))
                    controller.set_scroll_speed(speed)
                except ValueError:
                    print("请输入有效的数字")
            elif command == '5':
                try:
                    interval = float(input("请输入滚动间隔 (0.01-1.0秒): "))
                    controller.set_scroll_interval(interval)
                except ValueError:
                    print("请输入有效的数字")
            elif command == 'q':
                controller.stop_scrolling()
                print("程序已退出")
                break
            else:
                print("未知命令，请重新输入")
    except KeyboardInterrupt:
        controller.stop_scrolling()
        print("程序已中断退出")


if __name__ == "__main__":
    main()