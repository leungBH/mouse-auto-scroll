import tkinter as tk
from tkinter import ttk, messagebox
import pyautogui
import time
import threading

class MouseControllerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("鼠标控制程序")
        self.root.geometry("450x350")  # 增大窗口尺寸
        self.root.resizable(True, True)  # 允许窗口调整大小
        
        # 设置中文字体
        self.style = ttk.Style()
        self.style.configure(
            "TLabel", 
            font=("SimHei", 10),
            foreground="#333333"
        )
        self.style.configure(
            "TButton", 
            font=("SimHei", 10),
            padding=5
        )
        self.style.configure(
            "TEntry", 
            font=("SimHei", 10)
        )
        
        # 初始化鼠标控制器
        self.controller = MouseController()
        
        # 创建界面组件
        self.create_widgets()
        
        # 设置窗口关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def create_widgets(self):
        # 创建主框架，使用网格布局更灵活
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 创建标题标签
        title_label = ttk.Label(main_frame, text="鼠标自动滚动控制器", font=("SimHei", 14, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # 创建设置框架
        settings_frame = ttk.LabelFrame(main_frame, text="设置", padding="10")
        settings_frame.grid(row=1, column=0, columnspan=3, sticky="ew", pady=(0, 15))
        settings_frame.columnconfigure(1, weight=1)  # 让输入框能够伸展
        
        # 滚动速度设置
        ttk.Label(settings_frame, text="滚动速度: ", width=10).grid(row=0, column=0, sticky="w", padx=(0, 5), pady=(0, 10))
        self.speed_var = tk.StringVar(value=str(self.controller.scroll_speed))
        speed_entry = ttk.Entry(settings_frame, textvariable=self.speed_var, width=10)
        speed_entry.grid(row=0, column=1, sticky="w", padx=(0, 5), pady=(0, 10))
        ttk.Label(settings_frame, text="(1-100)").grid(row=0, column=2, sticky="w", pady=(0, 10))
        
        # 滚动间隔设置
        ttk.Label(settings_frame, text="滚动间隔: ", width=10).grid(row=1, column=0, sticky="w", padx=(0, 5), pady=(0, 10))
        self.interval_var = tk.StringVar(value=str(self.controller.scroll_interval))
        interval_entry = ttk.Entry(settings_frame, textvariable=self.interval_var, width=10)
        interval_entry.grid(row=1, column=1, sticky="w", padx=(0, 5), pady=(0, 10))
        ttk.Label(settings_frame, text="(0.01-1.0秒)").grid(row=1, column=2, sticky="w", pady=(0, 10))
        
        # 滚动方向设置
        ttk.Label(settings_frame, text="滚动方向: ", width=10).grid(row=2, column=0, sticky="w", padx=(0, 5), pady=(0, 10))
        self.direction_var = tk.StringVar(value="向上")
        direction_combobox = ttk.Combobox(settings_frame, textvariable=self.direction_var, values=["向上", "向下"], width=8, state="readonly")
        direction_combobox.grid(row=2, column=1, sticky="w", padx=(0, 5), pady=(0, 10))
        
        # 创建按钮框架，使用网格布局确保按钮不会被截断
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=2, column=0, columnspan=3, pady=(10, 15))
        
        # 设置按钮
        self.set_button = ttk.Button(buttons_frame, text="应用设置", command=self.apply_settings, width=10)
        self.set_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # 启动按钮
        self.start_button = ttk.Button(buttons_frame, text="开始滚动", command=self.start_scrolling, width=10)
        self.start_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # 停止按钮
        self.stop_button = ttk.Button(buttons_frame, text="停止滚动", command=self.stop_scrolling, width=10)
        self.stop_button.pack(side=tk.LEFT)
        
        # 创建状态标签
        self.status_var = tk.StringVar(value="就绪")
        status_label = ttk.Label(main_frame, textvariable=self.status_var, foreground="#0066CC")
        status_label.grid(row=3, column=0, columnspan=3, sticky="w", pady=(10, 0))
        
        # 配置列权重，使界面能够自适应宽度
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.columnconfigure(2, weight=1)
    
    def apply_settings(self):
        try:
            # 获取并验证滚动速度
            speed = int(self.speed_var.get())
            if not (1 <= speed <= 100):
                messagebox.showerror("错误", "滚动速度必须在1-100之间")
                return
            
            # 获取并验证滚动间隔
            interval = float(self.interval_var.get())
            if not (0.01 <= interval <= 1.0):
                messagebox.showerror("错误", "滚动间隔必须在0.01-1.0秒之间")
                return
            
            # 获取滚动方向
            direction = 1 if self.direction_var.get() == "向上" else -1
            
            # 应用设置
            self.controller.set_scroll_speed(speed)
            self.controller.set_scroll_interval(interval)
            self.controller.set_scroll_direction(direction)
            
            # 更新状态
            dir_text = "向上" if direction == 1 else "向下"
            self.status_var.set(f"设置已应用: 速度={speed}, 间隔={interval}秒, 方向={dir_text}")
            
        except ValueError:
            messagebox.showerror("错误", "请输入有效的数字")
    
    def start_scrolling(self):
        # 获取滚动方向并应用
        direction = 1 if self.direction_var.get() == "向上" else -1
        self.controller.set_scroll_direction(direction)
        
        self.controller.start_scrolling()
        dir_text = "向上" if direction == 1 else "向下"
        self.status_var.set(f"正在滚动: 速度={self.controller.scroll_speed}, 间隔={self.controller.scroll_interval}秒, 方向={dir_text}")
    
    def stop_scrolling(self):
        self.controller.stop_scrolling()
        self.status_var.set("已停止滚动")
    
    def on_closing(self):
        # 确保停止滚动
        self.controller.stop_scrolling()
        self.root.destroy()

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
        # 设置滚动速度，速度值越大，滚动越快
        self.scroll_speed = max(1, min(speed, 100))  # 限制速度在1-100之间
    
    def set_scroll_direction(self, direction):
        # 设置滚动方向，1表示向上，-1表示向下
        self.scroll_direction = 1 if direction > 0 else -1
    
    def set_scroll_interval(self, interval):
        # 设置滚动间隔，间隔越小，滚动越快
        self.scroll_interval = max(0.01, min(interval, 1.0))  # 限制间隔在0.01-1.0秒之间
    
    def _scroll_task(self):
        # 滚动任务的内部方法
        while self.running:
            pyautogui.scroll(self.scroll_speed * self.scroll_direction)
            time.sleep(self.scroll_interval)
    
    def start_scrolling(self):
        # 开始自动滚动
        if not self.running:
            self.running = True
            self.scroll_thread = threading.Thread(target=self._scroll_task)
            self.scroll_thread.daemon = True
            self.scroll_thread.start()
    
    def stop_scrolling(self):
        # 停止自动滚动
        if self.running:
            self.running = False
            if self.scroll_thread:
                self.scroll_thread.join(timeout=1.0)  # 等待线程结束

if __name__ == "__main__":
    # 创建主窗口
    root = tk.Tk()
    
    # 创建并运行GUI应用
    app = MouseControllerGUI(root)
    
    # 启动主循环
    root.mainloop()