# 导入Kivy核心组件
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

# 配置窗口样式（仅电脑端运行时生效，安卓端自动适配手机屏幕）
Window.size = (360, 640)  # 模拟手机竖屏尺寸
Window.clearcolor = (1, 1, 1, 1)  # 背景色设置为白色

# 定义业主车牌号列表（可自行修改、添加、删除，支持完整车牌号含字母+数字）
OWNER_CAR_PLATES = [
    "京A12345",
    "沪B67890",
    "粤C01234",
    "苏D56789",
    "浙E98765",
    "川F39871",  # 包含数字串3987，用于测试模糊匹配
    "鲁G83987"  # 包含数字串3987，用于测试模糊匹配
]


# 定义界面布局和核心业务逻辑（集成中文显示+模糊匹配+动态颜色）
class CarPlateQueryLayout(BoxLayout):
    def __init__(self, **kwargs):
        super(CarPlateQueryLayout, self).__init__(**kwargs)
        # 设置布局方向为垂直（控件从上到下依次排列）
        self.orientation = "vertical"
        self.padding = 40  # 布局内边距（避免控件贴屏幕边缘）
        self.spacing = 20  # 控件之间的间距

        # 1. 标题标签（添加font_name指定中文字体）
        self.title_label = Label(
            text="业主车牌号模糊查询（输入数字）",
            font_size=26,
            color=(0, 0, 0, 1),  # 字体颜色为黑色
            font_name="SimHei.ttf"  # 绑定中文字体文件，需与项目中的字体文件名一致
        )
        self.add_widget(self.title_label)

        # 2. 结果显示标签（移到查询区域上方，初始无内容，动态修改颜色和文本）
        self.result_label = Label(
            text="",
            font_size=28,
            font_name="SimHei.ttf"  # 指定中文字体
        )
        self.add_widget(self.result_label)

        # 3. 车牌号数字输入框（支持中文提示文字显示）
        self.plate_input = TextInput(
            hint_text="请输入数字串（如：3987）",
            font_size=24,
            multiline=False,  # 禁止多行输入
            padding_y=[15, 15],  # 上下内边距，优化点击和输入体验
            hint_text_color=(0.5, 0.5, 0.5, 1),  # 提示文字灰色
            font_name="SimHei.ttf"  # 指定中文字体，确保提示文字正常显示
        )
        self.add_widget(self.plate_input)

        # 4. 查询按钮（中文文字正常显示）
        self.query_btn = Button(
            text="查询",
            font_size=26,
            background_color=(0, 0.7, 1, 1),  # 蓝色背景
            color=(1, 1, 1, 1),  # 白色字体
            font_name="SimHei.ttf"  # 指定中文字体
        )
        # 绑定按钮点击事件，关联查询方法
        self.query_btn.bind(on_press=self.query_car_plate)
        self.add_widget(self.query_btn)

        # 5. 清空按钮（中文文字正常显示）
        self.clear_btn = Button(
            text="清空输入",
            font_size=26,
            background_color=(0.8, 0.8, 0.8, 1),  # 灰色背景
            color=(0, 0, 0, 1),  # 黑色字体
            font_name="SimHei.ttf"  # 指定中文字体
        )
        # 绑定清空按钮点击事件，关联清空方法
        self.clear_btn.bind(on_press=self.clear_input)
        self.add_widget(self.clear_btn)

    # 定义车牌号模糊查询核心方法（修改核心：数字串模糊匹配+动态颜色）
    def query_car_plate(self, instance):
        # 获取输入框内容，去除前后空格（避免用户误输入空格导致匹配失败）
        input_num = self.plate_input.text.strip()

        # 判空处理：若输入框为空，提示用户输入
        if not input_num:
            self.result_label.text = "请先输入数字串！"
            self.result_label.color = (0.5, 0.5, 0.5, 1)  # 提示文字灰色
            return

        # 模糊匹配逻辑：遍历业主车牌号列表，判断输入数字串是否是车牌号的子串
        is_owner = False
        match_plates = []  # 存储匹配到的业主车牌号
        for plate in OWNER_CAR_PLATES:
            if input_num in plate:  # 核心：模糊匹配，数字串在车牌号中即判定匹配
                is_owner = True
                match_plates.append(plate)

        # 动态设置结果文本和颜色（业主车绿色，非业主车红色）
        if is_owner:
            # 绿色：rgba格式(0, 0.8, 0, 1)（深绿醒目，可自行调整）
            self.result_label.color = (0, 0.8, 0, 1)
            if len(match_plates) == 1:
                self.result_label.text = f"✅ 匹配到业主车辆：\n{match_plates[0]}"
            else:
                self.result_label.text = f"✅ 匹配到{len(match_plates)}辆业主车辆：\n" + "\n".join(match_plates)
        else:
            # 红色：rgba格式(0.8, 0, 0, 1)（深红醒目，可自行调整）
            self.result_label.color = (0.8, 0, 0, 1)
            self.result_label.text = f"❌ 未匹配到业主车辆\n输入数字：{input_num}"

    # 定义清空输入和结果的方法
    def clear_input(self, instance):
        self.plate_input.text = ""  # 清空输入框内容
        self.result_label.text = ""  # 清空结果显示标签内容
        self.result_label.color = (0, 0, 0, 1)  # 重置标签颜色为黑色


# 定义应用主类
class CarPlateQueryApp(App):
    def build(self):
        # 设置应用窗口标题（仅电脑端生效）
        self.title = "业主车牌号模糊查询"
        return CarPlateQueryLayout()


# 运行应用（仅电脑端测试时生效，安卓端打包后自动执行）
if __name__ == '__main__':
    CarPlateQueryApp().run()