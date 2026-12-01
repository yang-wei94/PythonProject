import streamlit as st


# 设置页面的配置项
st.set_page_config(
    page_title="可爱小宝贝",
    page_icon="🧊",
    # 布局
    layout="wide",

    # 侧边栏
    initial_sidebar_state="expanded",
    menu_items={
        'get help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)





# 大标题
st.title("可爱小公主: 贝贝!")
st.header("你和妈妈都是爸爸的心头肉~")
st.subheader("Streamlit 二级标题")

# 段落文字
st.write("小宝贝,家里的'掌上明珠',可爱,调皮,家里最受宠的小公主.")
st.write("这位小公主,爱笑活泼,还会哄一家人开心.有时憨憨的,像一个傻大姐.有时古灵精怪,总喜欢作弄爷爷奶奶.有时又乖张跋扈,总会'欺负'她的爸爸.")
st.write("虽然不爱学习,但是可爱懂事,能照顾妈妈的情绪,充当家里的开心果.希望她永远开心快乐,没有烦恼.健健康康的长大!")



# 图片
st.image("./resources/image.JPG",width=300)

# # 音频
# st.audio
#
# # logo
# st.logo


# 视频
st.video("./resources/贝贝.MOV",width=300)

# 表格
student_data = {
    "姓名": ["小贝贝", "胡敏", "杨威", "王振平","杨如海"],
    "学号": ["2026001","2026002", "2026003", "2026004", "2026005"],
    "语文": [90, 80, 70, 60, 80],
    "数学": [80, 70, 90, 60, 50],
    "英语": [90, 70, 60, 50, 60],
    "总分": [260, 220, 220, 170, 190]

}
st.table(student_data)

# 输入框
# 普通输入框
name = st.text_input("请输入姓名")
st.write(f"您输入的姓名为:{name}")

# 密码输入框
password = st.text_input("请输入密码",type="password")
st.write(f"您输入的密码为:{password}")

# 单选按钮

gender = st.radio("请输入你的性别", ["男", "女", "未知"], index=2)
st.write(f"你的性别为:{gender}")
