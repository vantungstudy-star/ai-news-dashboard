
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# ============================================================
# CẤU HÌNH TRANG
# ============================================================

st.set_page_config(
    page_title="AI News Dashboard",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CSS - GIAO DIỆN
# ============================================================

st.markdown("""
<style>

    /* Tổng thể */
    .main {
        background-color: #f5f7fb;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111827;
    }

    section[data-testid="stSidebar"] * {
        color: white;
    }

    /* Tiêu đề */
    .main-title {
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .sub-title {
        color: #6b7280;
        font-size: 15px;
        margin-bottom: 25px;
    }

    /* Card */
    .stat-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        border: 1px solid #e5e7eb;
    }

    .stat-title {
        color: #6b7280;
        font-size: 14px;
    }

    .stat-value {
        font-size: 28px;
        font-weight: 700;
        margin-top: 5px;
    }

    /* News card */
    .news-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        margin-bottom: 15px;
    }

    .news-title {
        font-size: 18px;
        font-weight: 600;
    }

    .news-source {
        color: #6b7280;
        font-size: 13px;
    }

    .tag {
        display: inline-block;
        padding: 4px 10px;
        border-radius: 20px;
        background-color: #eef2ff;
        color: #4f46e5;
        font-size: 12px;
        margin-right: 5px;
    }

</style>
""", unsafe_allow_html=True)


# ============================================================
# DỮ LIỆU MẪU
# Sau này thay bằng dữ liệu từ RSS/API/Database
# ============================================================

news_data = [
    {
        "title": "OpenAI công bố những tiến bộ mới trong AI",
        "source": "TechCrunch",
        "category": "AI",
        "time": "10 phút trước",
        "sentiment": "Positive",
        "summary": "Những tiến bộ mới trong trí tuệ nhân tạo đang mở ra nhiều ứng dụng mới."
    },
    {
        "title": "NVIDIA ra mắt thế hệ GPU mới dành cho AI",
        "source": "Reuters",
        "category": "Technology",
        "time": "25 phút trước",
        "sentiment": "Positive",
        "summary": "NVIDIA tiếp tục mở rộng hệ sinh thái phần cứng phục vụ các mô hình AI."
    },
    {
        "title": "Google nghiên cứu mô hình AI thế hệ mới",
        "source": "BBC",
        "category": "AI",
        "time": "40 phút trước",
        "sentiment": "Neutral",
        "summary": "Google đang tập trung phát triển các mô hình AI có khả năng xử lý nhiều loại dữ liệu."
    },
    {
        "title": "Thị trường công nghệ tiếp tục tăng trưởng",
        "source": "CNN",
        "category": "Business",
        "time": "1 giờ trước",
        "sentiment": "Positive",
        "summary": "Thị trường công nghệ ghi nhận nhiều tín hiệu tích cực trong thời gian gần đây."
    },
    {
        "title": "Nghiên cứu mới về tác động của AI",
        "source": "MIT News",
        "category": "Science",
        "time": "2 giờ trước",
        "sentiment": "Neutral",
        "summary": "Một nghiên cứu mới phân tích những tác động của AI đối với xã hội."
    }
]

df = pd.DataFrame(news_data)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## 🤖 AI NEWS")

    st.markdown("---")

    menu = st.radio(
        "MENU",
        [
            "🏠 Tổng quan",
            "📰 Tin tức",
            "📡 Nguồn tin",
            "🤖 AI Processing",
            "📊 Phân tích",
            "⚙️ Cài đặt"
        ]
    )

    st.markdown("---")

    st.markdown("### Hệ thống")

    st.success("● Hệ thống đang hoạt động")

    st.markdown(
        f"""
        <div style="font-size:13px;color:#d1d5db;">
        Cập nhật lần cuối<br>
        {datetime.now().strftime("%d/%m/%Y %H:%M")}
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# HEADER
# ============================================================

col1, col2 = st.columns([4, 1])

with col1:
    st.markdown(
        '<div class="main-title">AI News Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">Hệ thống tổng hợp, phân tích và tóm tắt tin tức bằng AI</div>',
        unsafe_allow_html=True
    )

with col2:
    st.text_input(
        "🔍",
        placeholder="Tìm kiếm..."
    )


# ============================================================
# TRANG TỔNG QUAN
# ============================================================

if menu == "🏠 Tổng quan":

    # -------------------------
    # KPI
    # -------------------------

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-title">📰 Tổng số tin</div>
            <div class="stat-value">1,245</div>
            <div style="color:green;">↑ 12.5%</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-title">📡 Nguồn tin</div>
            <div class="stat-value">25</div>
            <div style="color:green;">↑ 3 nguồn</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-title">🤖 Đã xử lý AI</div>
            <div class="stat-value">980</div>
            <div style="color:green;">78.7%</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-title">🔥 Tin nổi bật</div>
            <div class="stat-value">18</div>
            <div style="color:orange;">Trending</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # -------------------------
    # BIỂU ĐỒ
    # -------------------------

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📈 Tin tức theo thời gian")

        time_data = pd.DataFrame({
            "Ngày": [
                "25/08",
                "26/08",
                "27/08",
                "28/08",
                "29/08"
            ],
            "Số tin": [
                180,
                240,
                210,
                320,
                295
            ]
        })

        fig = px.line(
            time_data,
            x="Ngày",
            y="Số tin",
            markers=True
        )

        fig.update_layout(
            height=350,
            margin=dict(l=10, r=10, t=20, b=10)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("📊 Tin tức theo chủ đề")

        category_data = pd.DataFrame({
            "Chủ đề": [
                "AI",
                "Technology",
                "Business",
                "Science",
                "Sports"
            ],
            "Số tin": [
                420,
                310,
                210,
                180,
                125
            ]
        })

        fig = px.bar(
            category_data,
            x="Chủ đề",
            y="Số tin"
        )

        fig.update_layout(
            height=350,
            margin=dict(l=10, r=10, t=20, b=10)
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # -------------------------
    # TIN MỚI NHẤT
    # -------------------------

    st.subheader("📰 Tin tức mới nhất")

    for news in news_data[:4]:

        st.markdown(
            f"""
            <div class="news-card">

                <div class="news-title">
                    {news["title"]}
                </div>

                <div class="news-source">
                    📡 {news["source"]} &nbsp; | &nbsp;
                    🕐 {news["time"]}
                </div>

                <br>

                <span class="tag">
                    {news["category"]}
                </span>

                <span class="tag">
                    AI Summary
                </span>

                <p>
                    {news["summary"]}
                </p>

            </div>
            """,
            unsafe_allow_html=True
        )


# ============================================================
# TRANG TIN TỨC
# ============================================================

elif menu == "📰 Tin tức":

    st.subheader("📰 Quản lý tin tức")

    col1, col2, col3 = st.columns(3)

    with col1:
        category = st.selectbox(
            "Chủ đề",
            ["Tất cả", "AI", "Technology", "Business", "Science"]
        )

    with col2:
        source = st.selectbox(
            "Nguồn",
            ["Tất cả", "TechCrunch", "Reuters", "BBC", "CNN", "MIT News"]
        )

    with col3:
        search = st.text_input(
            "Tìm kiếm bài viết"
        )

    filtered_df = df.copy()

    if category != "Tất cả":
        filtered_df = filtered_df[
            filtered_df["category"] == category
        ]

    if source != "Tất cả":
        filtered_df = filtered_df[
            filtered_df["source"] == source
        ]

    if search:
        filtered_df = filtered_df[
            filtered_df["title"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.write(
        f"Hiển thị **{len(filtered_df)}** bài viết"
    )

    for _, news in filtered_df.iterrows():

        with st.expander(
            f"📰 {news['title']}"
        ):

            st.write(
                f"**Nguồn:** {news['source']}"
            )

            st.write(
                f"**Chủ đề:** {news['category']}"
            )

            st.write(
                f"**Thời gian:** {news['time']}"
            )

            st.write("### 🤖 AI Summary")

            st.info(
                news["summary"]
            )

            st.write(
                f"**Sentiment:** {news['sentiment']}"
            )


# ============================================================
# NGUỒN TIN
# ============================================================

elif menu == "📡 Nguồn tin":

    st.subheader("📡 Quản lý nguồn tin")

    col1, col2 = st.columns([3, 1])

    with col1:
        st.info(
            "Quản lý các nguồn RSS / Website được hệ thống sử dụng."
        )

    with col2:
        if st.button(
            "➕ Thêm nguồn",
            use_container_width=True
        ):
            st.session_state["add_source"] = True

    if st.session_state.get("add_source", False):

        st.markdown("### Thêm nguồn mới")

        name = st.text_input(
            "Tên nguồn"
        )

        url = st.text_input(
            "RSS / URL"
        )

        if st.button("Lưu nguồn"):

            if name and url:
                st.success(
                    f"Đã thêm nguồn: {name}"
                )

                st.session_state["add_source"] = False

            else:
                st.warning(
                    "Vui lòng nhập đầy đủ thông tin."
                )

    st.markdown("---")

    sources = pd.DataFrame({
        "Nguồn": [
            "Reuters",
            "BBC",
            "CNN",
            "TechCrunch",
            "MIT News"
        ],
        "Trạng thái": [
            "🟢 Active",
            "🟢 Active",
            "🟢 Active",
            "🟢 Active",
            "🟢 Active"
        ],
        "Số bài": [
            320,
            280,
            240,
            210,
            195
        ]
    })

    st.dataframe(
        sources,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# AI PROCESSING
# ============================================================

elif menu == "🤖 AI Processing":

    st.subheader("🤖 AI Processing")

    st.write(
        "Khu vực xử lý dữ liệu bằng Artificial Intelligence."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Đang chờ xử lý",
            "265"
        )

    with col2:
        st.metric(
            "Đã xử lý",
            "980"
        )

    with col3:
        st.metric(
            "Tỷ lệ hoàn thành",
            "78.7%"
        )

    st.markdown("---")

    st.subheader("Các tác vụ AI")

    task1, task2 = st.columns(2)

    with task1:

        st.markdown("### 📝 Tóm tắt tin tức")

        if st.button(
            "▶ Chạy AI Summarization",
            use_container_width=True
        ):
            st.success(
                "Đã bắt đầu quá trình tóm tắt."
            )

    with task2:

        st.markdown("### 🏷️ Phân loại tin tức")

        if st.button(
            "▶ Chạy AI Classification",
            use_container_width=True
        ):
            st.success(
                "Đã bắt đầu phân loại tin tức."
            )

    st.markdown("---")

    st.subheader("Các chức năng AI")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "📝 **Summarization**\n\n"
            "Tự động tóm tắt bài báo."
        )

    with col2:
        st.info(
            "🏷️ **Classification**\n\n"
            "Phân loại bài báo theo chủ đề."
        )

    with col3:
        st.info(
            "😊 **Sentiment Analysis**\n\n"
            "Phân tích cảm xúc của bài viết."
        )


# ============================================================
# PHÂN TÍCH
# ============================================================

elif menu == "📊 Phân tích":

    st.subheader("📊 Phân tích dữ liệu tin tức")

    col1, col2 = st.columns(2)

    with col1:

        sentiment_data = pd.DataFrame({
            "Sentiment": [
                "Positive",
                "Neutral",
                "Negative"
            ],
            "Số bài": [
                520,
                590,
                135
            ]
        })

        fig = px.pie(
            sentiment_data,
            names="Sentiment",
            values="Số bài",
            title="Phân bố cảm xúc"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        source_data = pd.DataFrame({
            "Nguồn": [
                "Reuters",
                "BBC",
                "CNN",
                "TechCrunch",
                "MIT News"
            ],
            "Số bài": [
                320,
                280,
                240,
                210,
                195
            ]
        })

        fig = px.bar(
            source_data,
            x="Nguồn",
            y="Số bài",
            title="Số lượng tin theo nguồn"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("🔥 Chủ đề nổi bật")

    trending = pd.DataFrame({
        "Từ khóa": [
            "AI",
            "NVIDIA",
            "OpenAI",
            "Google",
            "Microsoft",
            "ChatGPT"
        ],
        "Số lần xuất hiện": [
            520,
            380,
            350,
            310,
            270,
            250
        ]
    })

    st.dataframe(
        trending,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# CÀI ĐẶT
# ============================================================

elif menu == "⚙️ Cài đặt":

    st.subheader("⚙️ Cài đặt hệ thống")

    st.markdown("### 🤖 AI")

    model = st.selectbox(
        "Mô hình AI",
        [
            "GPT",
            "Gemini",
            "Claude",
            "Local LLM"
        ]
    )

    summary_length = st.slider(
        "Độ dài bản tóm tắt",
        1,
        10,
        5
    )

    st.markdown("### 📡 Thu thập dữ liệu")

    auto_update = st.toggle(
        "Tự động cập nhật tin tức",
        value=True
    )

    interval = st.selectbox(
        "Tần suất cập nhật",
        [
            "5 phút",
            "15 phút",
            "30 phút",
            "1 giờ",
            "6 giờ"
        ]
    )

    st.markdown("### 🎨 Giao diện")

    dark_mode = st.toggle(
        "Dark mode"
    )

    if st.button(
        "💾 Lưu cài đặt"
    ):
        st.success(
            "Đã lưu cài đặt!"
        )

