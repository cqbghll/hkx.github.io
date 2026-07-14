import pandas as pd


# ==========================
# 自动识别评论字段
# ==========================

def detect_comment_column(df):

    keywords = [

        "comment",
        "content",
        "text",
        "review",
        "message",
        "评论",
        "内容",
        "回复"

    ]


    for col in df.columns:

        col_lower = str(col).lower()


        for k in keywords:

            if k.lower() in col_lower:

                return col


    return None




# ==========================
# 评论清洗
# ==========================

def clean_comments(series):


    comments = series.dropna().astype(str)



    # 去除空白

    comments = comments.apply(

        lambda x:x.strip()

    )



    # 删除空字符串

    comments = comments[

        comments != ""

    ]



    # 去重

    comments = comments.drop_duplicates()



    # 删除过短内容

    comments = comments[

        comments.str.len() >= 3

    ]



    return comments.tolist()