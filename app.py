import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv

from ai import analyze_comments
from utils import clean_comments, detect_comment_column


# ==========================
# 环境配置
# ==========================

load_dotenv()


# ==========================
# 页面设置
# ==========================

st.set_page_config(
    page_title="Game Community AI",
    page_icon="🎮",
    layout="wide"
)


# ==========================
# 标题
# ==========================

st.title("🎮 Game Community AI")
st.subheader("游戏社区舆情智能分析助手")

st.write(
    """
    上传 Steam / YouTube 社区评论数据，
    AI 将自动分析玩家情绪、热门话题以及运营建议。
    """
)


st.divider()


# ==========================
# 上传文件
# ==========================

uploaded_file = st.file_uploader(
    "📂 上传评论文件（Excel / CSV）",
    type=["xlsx", "xls", "csv"]
)


if uploaded_file:


    # ==========================
    # 读取文件
    # ==========================

    try:

        if uploaded_file.name.endswith(".csv"):

            df = pd.read_csv(uploaded_file)

        else:

            df = pd.read_excel(uploaded_file)


    except Exception as e:

        st.error(f"文件读取失败：{e}")

        st.stop()



    st.success(
        f"成功读取 {len(df)} 条数据"
    )


    st.divider()



    # ==========================
    # 数据预览
    # ==========================

    st.subheader("📋 数据预览")


    st.dataframe(
        df.head(10),
        use_container_width=True
    )


    st.divider()



    # ==========================
    # 评论字段选择
    # ==========================


    st.subheader("💬 评论字段")


    auto_column = detect_comment_column(df)


    if auto_column:

        default_index = list(df.columns).index(auto_column)

    else:

        default_index = 0



    comment_column = st.selectbox(

        "请选择玩家评论所在字段",

        df.columns,

        index=default_index

    )


    st.info(
        f"当前分析字段：{comment_column}"
    )


    st.divider()



    # ==========================
    # 数据清洗
    # ==========================


    if st.button(
        "🧹 数据预处理",
        use_container_width=True
    ):


        comments = clean_comments(
            df[comment_column]
        )


        st.session_state["comments"] = comments


        st.success(
            f"清洗完成，有效评论 {len(comments)} 条"
        )


    if "comments" in st.session_state:

        comments = st.session_state["comments"]

        st.write(
            f"当前有效评论数量：{len(comments)}"
        )


        with st.expander("查看部分评论"):

            for i, c in enumerate(comments[:10]):

                st.write(
                    f"{i+1}. {c}"
                )



    st.divider()
    # ==========================
    # AI分析区域
    # ==========================

    st.subheader("🤖 AI智能分析")


    if "comments" not in st.session_state:

        st.warning(
            "请先点击「数据预处理」"
        )


    else:


        comments = st.session_state["comments"]



        analysis_type = st.multiselect(

            "选择分析内容",

            [
                "😊 情绪分析",
                "🔥 热门话题",
                "⚠️ 玩家痛点",
                "💡 运营建议"
            ],

            default=[

                "😊 情绪分析",

                "🔥 热门话题",

                "💡 运营建议"

            ]

        )



        st.divider()



        if st.button(

            "🚀 开始AI分析",

            use_container_width=True

        ):



            if len(comments) == 0:

                st.error(
                    "没有有效评论"
                )

                st.stop()



            progress = st.progress(0)

            status = st.empty()



            status.write(
                "正在准备评论数据..."
            )



            result = analyze_comments(

                comments,

                analysis_type

            )



            progress.progress(100)


            status.write(
                "AI分析完成！"
            )


            st.session_state["result"] = result



        # ==========================
        # 展示分析结果
        # ==========================


        if "result" in st.session_state:


            result = st.session_state["result"]


            st.divider()


            st.subheader(
                "📊 分析结果"
            )


            if isinstance(result, dict):


                if "sentiment" in result:

                    st.markdown(
                        "## 😊 情绪分析"
                    )

                    st.write(
                        result["sentiment"]
                    )



                if "topics" in result:

                    st.markdown(
                        "## 🔥 热门话题"
                    )

                    st.write(
                        result["topics"]
                    )



                if "pain_points" in result:

                    st.markdown(
                        "## ⚠️ 玩家痛点"
                    )

                    st.write(
                        result["pain_points"]
                    )



                if "suggestions" in result:

                    st.markdown(
                        "## 💡 运营建议"
                    )

                    st.write(
                        result["suggestions"]
                    )



            else:

                st.markdown(
                    result
                )



            st.divider()


            # ==========================
            # 下载报告
            # ==========================


            report_text = str(result)



            st.download_button(

                label="📄 导出分析结果",

                data=report_text,

                file_name="GameCommunity_Report.txt",

                mime="text/plain"

            )