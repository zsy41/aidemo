"""
AI 爆款电商营销 Agent — Streamlit 交互式 Demo
================================================
本 Demo 使用 Mock 数据模拟多 Agent 协作流程。
未来接入真实 API 时，请搜索注释标记：# TODO: API
"""

import time
from typing import Any

import streamlit as st

# ─────────────────────────────────────────────
# 页面全局配置
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AI 爆款电商营销 Agent",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# 自定义 CSS — 科技感 / 现代化 UI
# ─────────────────────────────────────────────
st.markdown(
    """
<style>
    /* 全局背景渐变 */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }

    /* 侧边栏样式 */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-right: 1px solid rgba(0, 255, 255, 0.15);
    }
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #00d4ff !important;
    }

    /* 主标题 */
    .main-title {
        font-size: 2.4rem;
        font-weight: 800;
        background: linear-gradient(90deg, #00d4ff, #7b2ff7, #f107a3);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.2rem;
        letter-spacing: 1px;
    }
    .main-subtitle {
        text-align: center;
        color: #8892b0;
        font-size: 1rem;
        margin-bottom: 2rem;
    }

    /* 卡片容器 */
    .agent-card {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(0, 212, 255, 0.2);
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
    }
    .agent-card h3 {
        color: #00d4ff;
        margin-top: 0;
    }

    /* 文案卡片 */
    .copy-card {
        background: rgba(255, 255, 255, 0.06);
        border-left: 4px solid #7b2ff7;
        border-radius: 0 12px 12px 0;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1.2rem;
    }
    .copy-card .style-tag {
        display: inline-block;
        background: linear-gradient(90deg, #7b2ff7, #f107a3);
        color: white;
        padding: 2px 12px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-bottom: 0.6rem;
    }

    /* Loading 动画 */
    .loading-container {
        text-align: center;
        padding: 3rem 0;
    }
    .loading-text {
        color: #00d4ff;
        font-size: 1.1rem;
        animation: pulse 1.5s ease-in-out infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.4; }
    }

    /* 状态徽章 */
    .status-badge {
        display: inline-block;
        background: rgba(0, 212, 255, 0.15);
        color: #00d4ff;
        border: 1px solid rgba(0, 212, 255, 0.4);
        padding: 4px 14px;
        border-radius: 20px;
        font-size: 0.85rem;
        margin: 0 4px;
    }

    /* Tab 样式微调 */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background: rgba(255,255,255,0.05);
        border-radius: 8px 8px 0 0;
        color: #8892b0;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: rgba(0, 212, 255, 0.15) !important;
        color: #00d4ff !important;
    }

    /* 图片容器 */
    .img-caption {
        text-align: center;
        color: #8892b0;
        font-size: 0.85rem;
        margin-top: 0.4rem;
    }

    /* 隐藏 Streamlit 默认 footer */
    footer { visibility: hidden; }
</style>
""",
    unsafe_allow_html=True,
)


# ─────────────────────────────────────────────
# Mock 数据生成函数
# 未来接入真实 API 时，替换以下三个函数即可
# ─────────────────────────────────────────────

def mock_strategy_agent(product: str, audience: str, selling_points: str) -> str:
    """
    策略 Agent — 输出市场定位与平台分发策略
    # TODO: API — 在此调用 LLM（如 GPT-4 / Claude）生成策略报告
    """
    audience_map = {
        "一二线白领": "25-35 岁都市职场人，追求品质睡眠与高效恢复",
        "精致宝妈": "28-40 岁有娃女性，关注家庭健康与自我关怀",
        "Z世代青年": "18-26 岁潮流青年，重视颜值、社交分享与性价比",
    }
    positioning = audience_map.get(audience, audience)

    return f"""
### 🎯 市场定位分析

| 维度 | 策略建议 |
|------|---------|
| **产品** | {product} |
| **目标人群** | {audience} — {positioning} |
| **核心卖点** | {selling_points[:80]}{"…" if len(selling_points) > 80 else ""} |
| **价格带** | ¥899 – ¥1,299（中高端睡眠科技品类） |
| **竞品差异** | 零压悬浮 + 智能温控，主打「云端级睡眠体验」 |

---

### 📡 平台分发策略

#### 1️⃣ 小红书 — 种草主阵地
- **内容形式**：开箱测评 + 睡眠 Vlog + 对比横评
- **KOL 层级**：头部 1 名 + 腰部 5 名 + KOC 20 名
- **投放预算**：总预算 40%，重点投「精致生活」「家居好物」标签
- **预期 ROI**：1:4.5

#### 2️⃣ 抖音 — 爆款引流
- **内容形式**：15s 痛点钩子 + 30s 产品演示 + 直播专场
- **话题标签**：#云端睡眠 #悬浮床垫测评 #打工人续命神器
- **投放预算**：总预算 35%，DOU+ 精准投放
- **预期 ROI**：1:3.8

#### 3️⃣ 天猫/京东 — 转化收口
- **页面策略**：详情页首屏放 AI 生成主图 + 3D 场景图
- **促销节点**：618 / 双11 满减 + 赠品（乳胶枕）
- **投放预算**：总预算 25%，直通车 + 超级推荐
- **预期 ROI**：1:6.2

---

### 📈 30 天执行节奏

```
Week 1  →  KOC 种草内容铺设（50+ 篇笔记）
Week 2  →  腰部 KOL 集中发布 + 抖音挑战赛
Week 3  →  头部 KOL 深度测评 + 直播预热
Week 4  →  大促爆发 + 用户 UGC 二次传播
```

> 💡 **策略 Agent 建议**：优先在小红书建立「云端睡眠」品类心智，再引流至电商平台完成转化闭环。
"""


def mock_copywriting_agent(product: str, audience: str, selling_points: str) -> list[dict[str, str]]:
    """
    文案 Agent — 输出 3 条不同风格的小红书爆款文案
    # TODO: API — 在此调用 LLM 生成多风格文案，可传入 temperature 参数控制创意度
    """
    copies = [
        {
            "style": "🔥 痛点共鸣型",
            "content": f"""😭 打工人真的太难了！！

每天加班到 11 点，回家往床上一躺——
硬邦邦的床垫硌得腰都要断了 💀

直到闺蜜安利了这款 **{product}** ✨
第一次躺上去，整个人像被云朵托住 🛏️☁️
零压悬浮技术，翻身零干扰，队友再也不会被吵醒！

{selling_points}

📦 开箱那一刻就被颜值惊艳到了
简约高级灰，随便一拍就是 ins 风家居大片 📸

姐妹们！！好的睡眠 = 免费的医美
这个投资真的值得 💯

#云端睡眠 #悬浮床垫 #打工人必备 #睡眠好物 #家居灵感 #品质生活 #床垫推荐 #改善睡眠""",
        },
        {
            "style": "✨ 精致生活型",
            "content": f"""🌙 给卧室来一次「云端升级」

作为一个对生活品质有要求的 {audience}
选床垫这件事，我研究了整整一个月 📋

最终锁定 → **{product}**

✅ 零压悬浮 · 脊椎零负担
✅ 智能温控 · 四季恒温舒适
✅ 抗菌面料 · 敏感肌友好
✅ 25cm 加厚 · 五星级酒店同款体验

{selling_points}

周末的早晨，阳光透过窗帘
赖在这张「云」上不想起来 ☕📖
这大概就是努力赚钱的意义吧 🤍

#精致生活 #卧室改造 #悬浮床垫 #睡眠美学 #家居好物 #氛围感卧室 #高品质生活 #床垫测评""",
        },
        {
            "style": "🎯 数据说服型",
            "content": f"""📊 花 3 万做睡眠监测，我发现了真相

🔬 实测数据说话：
· 深度睡眠时长 ↑ 47%
· 翻身次数 ↓ 62%
· 晨起腰背酸痛 ↓ 89%

测试对象：**{product}**
核心技术：零压悬浮 + 七区支撑

{selling_points}

💰 算笔账：
五星酒店睡一晚 ≈ ¥2000
这张床垫用 10 年，每晚只要 ¥0.3
但每一天都是 VIP 级睡眠体验 🏆

不是广告，是真实用了 30 天的测评
链接放评论区了，自行判断 👇

#睡眠科学 #床垫测评 #数据说话 #悬浮床垫 #深度睡眠 #家居投资 #理性消费 #好物分享""",
        },
    ]
    return copies


def mock_visual_agent(product: str) -> dict[str, list[dict[str, str]]]:
    """
    视觉 Agent — 返回商品首图 & 细节图占位 URL
    # TODO: API — 在此调用图像生成 API（如 DALL·E 3 / Midjourney / Stable Diffusion）
    #         传入参考图 + prompt，返回生成图片 URL 或本地路径
    """
    return {
        "hero_images": [
            {
                "url": "https://images.unsplash.com/photo-1631049307264-da0ec9d70304?w=800&h=600&fit=crop",
                "caption": f"🖼️ {product} — 电商主图（白底场景）",
            },
            {
                "url": "https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?w=800&h=600&fit=crop",
                "caption": f"🏠 {product} — 卧室氛围场景图",
            },
        ],
        "detail_images": [
            {
                "url": "https://images.unsplash.com/photo-1616628188858-900a895b7a7b?w=600&h=400&fit=crop",
                "caption": "🔍 零压悬浮层 — 材质细节特写",
            },
            {
                "url": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?w=600&h=400&fit=crop",
                "caption": "🧵 抗菌面料 — 纹理与工艺展示",
            },
            {
                "url": "https://images.unsplash.com/photo-1616486338812-3dadae4b4ace?w=600&h=400&fit=crop",
                "caption": "📐 25cm 加厚截面 — 七区支撑结构",
            },
        ],
    }


# ─────────────────────────────────────────────
# Agent 流水线调度器（模拟多 Agent 串行协作）
# # TODO: API — 未来可改为 asyncio 并行调度多个 Agent
# ─────────────────────────────────────────────

def run_marketing_pipeline(
    product: str,
    audience: str,
    selling_points: str,
    reference_images: list[Any] | None = None,
) -> dict[str, Any]:
    """
    调度策略 → 文案 → 视觉 三个 Agent，返回完整营销方案。
    reference_images: 用户上传的参考图，未来传给视觉 Agent 做 img2img。
    """
    # Step 1: 策略 Agent
    strategy = mock_strategy_agent(product, audience, selling_points)

    # Step 2: 文案 Agent
    copies = mock_copywriting_agent(product, audience, selling_points)

    # Step 3: 视觉 Agent（未来可将 reference_images 传入做风格迁移）
    visuals = mock_visual_agent(product)

    return {
        "strategy": strategy,
        "copies": copies,
        "visuals": visuals,
    }


# ─────────────────────────────────────────────
# 渲染函数 — 结果展示区
# ─────────────────────────────────────────────

def render_loading_animation():
    """模拟 AI 多 Agent 思考的 Loading 动画"""
    steps = [
        "🧠 策略 Agent 正在分析市场定位…",
        "✍️ 文案 Agent 正在撰写爆款笔记…",
        "🎨 视觉 Agent 正在生成商品主图…",
        "🔗 正在整合营销方案…",
    ]
    progress_bar = st.progress(0, text="⚡ AI 营销流水线启动中…")
    status_placeholder = st.empty()

    for i, step in enumerate(steps):
        status_placeholder.markdown(
            f'<div class="loading-container"><p class="loading-text">{step}</p></div>',
            unsafe_allow_html=True,
        )
        progress_bar.progress((i + 1) / len(steps), text=step)
        time.sleep(0.8)

    progress_bar.empty()
    status_placeholder.empty()


def render_strategy_tab(strategy_md: str):
    """Tab 1 — 策略 Agent 输出"""
    st.markdown(
        '<div class="agent-card">',
        unsafe_allow_html=True,
    )
    st.markdown(strategy_md)
    st.markdown("</div>", unsafe_allow_html=True)


def render_copywriting_tab(copies: list[dict[str, str]]):
    """Tab 2 — 文案 Agent 输出"""
    for i, copy in enumerate(copies, 1):
        st.markdown(
            f"""
<div class="copy-card">
    <span class="style-tag">{copy["style"]}</span>
    <p style="color:#ccd6f6; white-space:pre-wrap; line-height:1.8; margin:0;">
{copy["content"]}
    </p>
</div>
""",
            unsafe_allow_html=True,
        )
        # 一键复制按钮（Streamlit 原生）
        st.code(copy["content"], language=None)


def render_visual_tab(visuals: dict[str, list[dict[str, str]]]):
    """Tab 3 — 视觉 Agent 输出"""
    st.markdown("#### 🖼️ 电商商品首图")
    hero_cols = st.columns(len(visuals["hero_images"]))
    for col, img in zip(hero_cols, visuals["hero_images"]):
        with col:
            st.image(img["url"], use_container_width=True)
            st.markdown(
                f'<p class="img-caption">{img["caption"]}</p>',
                unsafe_allow_html=True,
            )

    st.markdown("---")
    st.markdown("#### 🔍 局部细节图")
    detail_cols = st.columns(len(visuals["detail_images"]))
    for col, img in zip(detail_cols, visuals["detail_images"]):
        with col:
            st.image(img["url"], use_container_width=True)
            st.markdown(
                f'<p class="img-caption">{img["caption"]}</p>',
                unsafe_allow_html=True,
            )


def render_results(result: dict[str, Any]):
    """渲染完整结果 Tabs"""
    st.markdown(
        """
<div style="text-align:center; margin-bottom:1.5rem;">
    <span class="status-badge">✅ 策略 Agent 完成</span>
    <span class="status-badge">✅ 文案 Agent 完成</span>
    <span class="status-badge">✅ 视觉 Agent 完成</span>
</div>
""",
        unsafe_allow_html=True,
    )

    tab_strategy, tab_copy, tab_visual = st.tabs(
        ["📊 策略 Agent", "✍️ 文案 Agent", "🎨 视觉 Agent"]
    )

    with tab_strategy:
        render_strategy_tab(result["strategy"])

    with tab_copy:
        render_copywriting_tab(result["copies"])

    with tab_visual:
        render_visual_tab(result["visuals"])


# ─────────────────────────────────────────────
# 主程序入口
# ─────────────────────────────────────────────

def main():
    # ── 左侧边栏：控制台 ──
    with st.sidebar:
        st.markdown("## 🎛️ 营销任务下发中心")
        st.markdown("---")

        product_name = st.text_input(
            "📦 产品名称",
            value="「云端漫步」悬浮床垫",
            help="输入您要推广的产品名称",
        )

        target_audience = st.selectbox(
            "👥 目标受众",
            options=["一二线白领", "精致宝妈", "Z世代青年"],
            index=0,
            help="选择核心目标用户群体",
        )

        selling_points = st.text_area(
            "💎 核心卖点",
            value="零压悬浮技术，七区支撑，智能温控面料，25cm 加厚，五星级睡眠体验",
            height=120,
            help="描述产品的核心竞争优势",
        )

        uploaded_files = st.file_uploader(
            "🖼️ 上传参考图",
            type=["png", "jpg", "jpeg", "webp"],
            accept_multiple_files=True,
            help="上传版型、花色等参考图，供视觉 Agent 参考",
        )

        if uploaded_files:
            st.markdown(f"✅ 已上传 **{len(uploaded_files)}** 张参考图")
            preview_cols = st.columns(min(len(uploaded_files), 3))
            for col, f in zip(preview_cols, uploaded_files[:3]):
                with col:
                    st.image(f, use_container_width=True)

        st.markdown("---")
        start_btn = st.button(
            "✨ 启动 AI 营销流水线",
            type="primary",
            use_container_width=True,
        )

    # ── 右侧主内容区：Agent 工作台 ──
    st.markdown(
        '<p class="main-title">🚀 AI 爆款营销生成引擎</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p class="main-subtitle">多 Agent 协作 · 策略 × 文案 × 视觉 · 一键生成完整营销方案</p>',
        unsafe_allow_html=True,
    )

    # 初始态：引导用户操作
    if "result" not in st.session_state:
        st.session_state.result = None

    if start_btn:
        if not product_name.strip():
            st.warning("⚠️ 请输入产品名称后再启动流水线")
        else:
            # 显示 Loading 动画
            render_loading_animation()

            # 运行 Agent 流水线
            # # TODO: API — 此处改为异步调用真实 Agent 服务
            st.session_state.result = run_marketing_pipeline(
                product=product_name.strip(),
                audience=target_audience,
                selling_points=selling_points.strip(),
                reference_images=uploaded_files,
            )
            st.success("🎉 营销方案生成完毕！请在下方查看各 Agent 输出结果。")
            st.balloons()

    # 展示结果
    if st.session_state.result:
        render_results(st.session_state.result)
    elif not start_btn:
        # 空态引导
        st.markdown(
            """
<div class="agent-card" style="text-align:center; padding:3rem;">
    <h3 style="color:#8892b0;">👈 请在左侧控制台填写产品信息</h3>
    <p style="color:#5a6480;">
        填写完成后，点击 <strong style="color:#00d4ff;">「✨ 启动 AI 营销流水线」</strong>
        <br>系统将自动调度策略、文案、视觉三大 Agent 为您生成完整方案
    </p>
</div>
""",
            unsafe_allow_html=True,
        )


if __name__ == "__main__":
    main()
