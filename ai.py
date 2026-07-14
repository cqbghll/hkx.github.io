import os
from dotenv import load_dotenv
from openai import OpenAI


# 读取.env
current_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(current_dir, ".env")

load_dotenv(env_path)


key = os.getenv("SILICONFLOW_API_KEY")

print("================")
print("env路径:", env_path)
print("key读取结果:", key)
print("================")


client = OpenAI(
    api_key=key,
    base_url="https://api.siliconflow.cn/v1"
)

# ==========================
# 读取环境变量
# ==========================


print(os.getenv("SILICONFLOW_API_KEY"))

client = OpenAI(

    api_key=os.getenv(
        "SILICONFLOW_API_KEY"
    ),

    base_url="https://api.siliconflow.cn/v1"

)



# ==========================
# 分批处理评论
# ==========================


def split_comments(
    comments,
    batch_size=20
):

    batches = []


    for i in range(
        0,
        len(comments),
        batch_size
    ):

        batches.append(
            comments[i:i+batch_size]
        )


    return batches




# ==========================
# 单批AI分析
# ==========================


def analyze_batch(

    comments,

    analysis_type

):


    text = "\n".join(

        [
            f"{i+1}. {c}"

            for i, c in enumerate(comments)

        ]

    )



    prompt = f"""

你是一名专业的海外游戏社区运营分析师。

请分析下面玩家评论：

{text}


请完成以下任务：

{analysis_type}


要求：

1. 基于玩家真实反馈分析，不要编造。

2. 总结玩家主要观点。

3. 输出简洁、适合游戏运营团队阅读的报告。


"""


    response = client.chat.completions.create(

        model="deepseek-ai/DeepSeek-V3",

        messages=[

            {

                "role":"user",

                "content":prompt

            }

        ],

        temperature=0.3

    )



    return response.choices[0].message.content




# ==========================
# 总结所有批次结果
# ==========================


def summarize_results(

    results

):


    combined = "\n\n".join(

        results

    )


    prompt = f"""

你是一名游戏海外发行负责人。


下面是多个AI分析结果：

{combined}


请生成最终社区舆情报告。


结构：

# 1. 玩家整体情绪

# 2. 高频讨论主题

# 3. 玩家主要痛点

# 4. 玩家喜欢的内容

# 5. 海外社区运营建议


要求：

- 简洁

- 数据驱动

- 适合提交给游戏运营团队

"""


    response = client.chat.completions.create(

        model="deepseek-ai/DeepSeek-V3",

        messages=[

            {

                "role":"user",

                "content":prompt

            }

        ],

        temperature=0.3

    )


    return response.choices[0].message.content




# ==========================
# 主分析函数
# ==========================


def analyze_comments(

    comments,

    analysis_type

):


    batches = split_comments(
        comments
    )


    results = []


    for batch in batches:


        result = analyze_batch(

            batch,

            analysis_type

        )


        results.append(
            result
        )



    final_result = summarize_results(

        results

    )


    return final_result
