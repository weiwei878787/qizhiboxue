import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import random
import re
import numpy as np
from datetime import datetime

# ========== 页面配置（移动端优化） ==========
st.set_page_config(
    page_title="AI 职业测评助手",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ========== 自定义 CSS ==========
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .main > div { padding: 0rem 0.5rem; }
    .card { background-color: #f8f9fa; border-radius: 10px; padding: 1rem; margin-bottom: 1rem; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
    h1 { font-size: 1.8rem; color: #1E3A8A; text-align: center; margin-top: 0.5rem; }
    h2 { font-size: 1.3rem; color: #1E3A8A; }
    .stButton button { width: 100%; background-color: #1E3A8A; color: white; border-radius: 20px; padding: 0.5rem; font-weight: bold; }
    .stButton button:hover { background-color: #3B82F6; }
    .stTextInput input, .stSelectbox select, .stTextArea textarea { border-radius: 20px; border: 1px solid #ced4da; padding: 0.5rem; }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1>🎓 启智博学 · AI 职业测评</h1>", unsafe_allow_html=True)
st.caption("基于霍兰德·STAR·职业锚理论 | 职业测评·趋势·简历·面试·规划")

# ========== session_state 初始化 ==========
if 'quiz_result' not in st.session_state:
    st.session_state.quiz_result = None
if 'holland_type' not in st.session_state:
    st.session_state.holland_type = None
if 'resume_score' not in st.session_state:
    st.session_state.resume_score = None
if 'interview_score' not in st.session_state:
    st.session_state.interview_score = None
if 'plan_result' not in st.session_state:
    st.session_state.plan_result = None

tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 职业兴趣测评", "📈 行业趋势分析", "📄 简历优化", "🎤 面试与规划", "📋 综合报告"])

# ================= 1. 职业兴趣测评（48题） =================
with tab1:
    st.markdown("<h2>🔍 职业兴趣测评</h2>", unsafe_allow_html=True)
    st.markdown("基于霍兰德职业兴趣理论 (RIASEC)，通过48道题目评估你的六种职业倾向。")

    holland_items = {
        "R": [
            "我喜欢修理机器或电器。", "我喜欢户外工作。", "我喜欢动手制作东西。",
            "我喜欢操作工具和机械。", "我喜欢解决技术问题。", "我喜欢体力劳动。",
            "我喜欢建造或修理房屋。", "我喜欢驾驶或操纵车辆。"
        ],
        "I": [
            "我喜欢探索自然规律。", "我喜欢进行科学实验。", "我喜欢解决数学难题。",
            "我喜欢阅读科学书籍。", "我喜欢分析复杂问题。", "我喜欢研究新事物。",
            "我喜欢独立思考问题。", "我喜欢观察和分析现象。"
        ],
        "A": [
            "我喜欢写作或创作。", "我喜欢绘画或设计。", "我喜欢音乐或表演。",
            "我喜欢自由表达观点。", "我喜欢想象和幻想。", "我喜欢创造独特作品。",
            "我喜欢欣赏艺术作品。", "我喜欢探索新创意。"
        ],
        "S": [
            "我喜欢帮助他人。", "我喜欢教导或培训别人。", "我喜欢与人沟通交流。",
            "我喜欢参与团队合作。", "我喜欢关心他人的需求。", "我喜欢组织社会活动。",
            "我喜欢解决人际矛盾。", "我喜欢为他人提供建议。"
        ],
        "E": [
            "我喜欢领导和指挥他人。", "我喜欢说服别人采纳我的观点。", "我喜欢销售或推广产品。",
            "我喜欢制定计划和策略。", "我喜欢竞争和挑战。", "我喜欢承担风险。",
            "我喜欢组织和策划活动。", "我喜欢追求权力和影响力。"
        ],
        "C": [
            "我喜欢处理数据和文件。", "我喜欢遵循程序和规则。", "我喜欢整理和归档资料。",
            "我喜欢进行精确的计算。", "我喜欢保持工作井然有序。", "我喜欢执行重复性任务。",
            "我喜欢记录和核对信息。", "我喜欢按照规定流程工作。"
        ]
    }

    quiz_state = {}
    type_names = {"R": "现实型", "I": "研究型", "A": "艺术型", "S": "社会型", "E": "企业型", "C": "常规型"}

    for type_code, items in holland_items.items():
        st.markdown(f"**{type_names[type_code]}**")
        for idx, item in enumerate(items):
            key = f"{type_code}_{idx}"
            quiz_state[key] = st.checkbox(item, key=key)
        st.markdown("---")

    if st.button("提交测评"):
        scores = {t: 0 for t in "RIASEC"}
        for key, checked in quiz_state.items():
            if checked:
                scores[key[0]] += 1
        sorted_types = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        holland_code = "".join([t[0] for t in sorted_types[:3]])
        type_occupations = {
            "R": "工程师、技师、建筑设计师、飞行员、技术员",
            "I": "科学家、研究员、数据分析师、医生、大学教授",
            "A": "艺术家、设计师、音乐家、编剧、导演",
            "S": "教师、社会工作者、心理咨询师、培训师、护士",
            "E": "企业家、销售经理、项目经理、律师、管理者",
            "C": "会计、行政专员、审计员、金融分析师、文员"
        }
        result = f"🎯 您的霍兰德代码：**{holland_code}**\n\n"
        result += "📌 各类型得分：\n"
        for t, score in scores.items():
            result += f"  {type_names[t]}：{score}/8\n"
        result += "\n📋 类型解读：\n"
        for code in holland_code:
            result += f"· {type_names[code]}：{type_occupations[code]}\n"
        result += "\n💡 建议：结合你的兴趣与能力，优先考虑上述推荐方向。"
        st.session_state.quiz_result = result
        st.session_state.holland_type = holland_code
        st.success("测评完成！请查看下方结果。")

    if st.session_state.quiz_result:
        st.markdown(st.session_state.quiz_result)

# ================= 2. 行业趋势分析 =================
with tab2:
    st.markdown("<h2>📈 行业趋势分析</h2>", unsafe_allow_html=True)
    industry = st.text_input("行业名称", value="人工智能")
    if st.button("开始分析"):
        seed = sum(ord(c) for c in industry)
        random.seed(seed)
        hotness = min(100, 60 + random.randint(15, 40))
        avg_hotness = 75
        years = [2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028, 2029]
        base = random.randint(18, 30)
        salaries = [base]
        for i in range(1, 9):
            if i >= 5:
                growth = random.uniform(0.03, 0.07)
            else:
                growth = random.uniform(0.05, 0.12)
            salaries.append(round(salaries[-1] * (1 + growth), 1))

        df_heat = pd.DataFrame({
            "类别": [industry, "全行业平均"],
            "热度": [hotness, avg_hotness]
        })
        fig1 = px.bar(df_heat, x="类别", y="热度", title=f"{industry} 行业热度对比", color="类别",
                      color_discrete_sequence=["#3B82F6", "#9CA3AF"])
        st.plotly_chart(fig1, use_container_width=True)

        df_salary = pd.DataFrame({"年份": years, "平均年薪": salaries})
        fig2 = px.line(df_salary, x="年份", y="平均年薪", title=f"{industry} 行业薪资趋势 (2021-2029)", markers=True)
        fig2.add_vline(x=2026.5, line_dash="dash", line_color="gray", annotation_text="预测开始",
                       annotation_position="top right")
        st.plotly_chart(fig2, use_container_width=True)

# ================= 3. 简历优化 =================
with tab3:
    st.markdown("<h2>📄 简历优化</h2>", unsafe_allow_html=True)
    with st.form("resume_form"):
        st.markdown("**基本信息**")
        name = st.text_input("姓名")
        gender = st.selectbox("性别", ["男", "女", "其他"])
        birth = st.text_input("出生日期 (如 1995-06-15)")
        marital = st.selectbox("婚姻状况", ["未婚", "已婚", "离异", "丧偶"])
        political = st.selectbox("政治面貌", ["中共党员", "共青团员", "群众", "其他"])
        nationality = st.text_input("民族")
        phone = st.text_input("手机号码")

        st.markdown("**教育经历**")
        school = st.text_input("学校名称")
        major = st.text_input("专业")
        degree = st.selectbox("学历", ["博士", "硕士", "本科", "大专", "高中"])
        edu_year = st.text_input("入学年份-毕业年份 (如 2018-2022)")

        st.markdown("**工作/实习经历**")
        exp_text = st.text_area("每行一个职位", height=100)

        st.markdown("**项目经历**")
        project = st.text_area("简要描述", height=80)

        st.markdown("**专业技能**")
        skills = st.text_input("技能关键词，逗号分隔")

        st.markdown("**特长/爱好**")
        hobby = st.text_input("特长描述")

        st.markdown("**证书 / 语言能力**")
        cert = st.text_input("例如：CET-6, 注册会计师")

        st.markdown("**求职意向**")
        target = st.text_input("目标职位")
        salary = st.text_input("期望薪资 (如 15k-20k)")
        location = st.text_input("期望工作地点")
        job_type = st.selectbox("工作性质", ["全职", "实习", "兼职", "灵活就业"])
        arrival = st.text_input("可到岗时间")

        st.markdown("**自我评价**")
        self_eval = st.text_area("自我评价", height=80)

        submitted = st.form_submit_button("开始分析简历")

    if submitted:
        if not name or not target:
            st.error("请至少填写姓名和目标职位")
        else:
            scores = {}
            suggestions = []
            completeness = 80
            if not birth: completeness -= 5
            if not phone: completeness -= 5
            scores["基本信息"] = completeness

            edu_score = 70
            if school and major:
                edu_score += 15
                suggestions.append(f"🎓 教育背景：{school} {major} {degree}")
            else:
                suggestions.append("⚠️ 教育经历不完整")
            if degree in ["博士", "硕士"]:
                edu_score += 10
            scores["教育背景"] = min(100, edu_score)

            exp_lines = [line for line in exp_text.split("\n") if line.strip()]
            if len(exp_lines) >= 2:
                exp_score = 85
                suggestions.append(f"✅ 包含 {len(exp_lines)} 段工作经历")
            elif len(exp_lines) == 1:
                exp_score = 65
                suggestions.append("⚠️ 工作经历较少")
            else:
                exp_score = 40
                suggestions.append("❌ 无工作经历")
            scores["工作经历"] = exp_score

            project_score = 80 if project else 50
            suggestions.append("✅ 填写了项目经历" if project else "⚠️ 缺少项目经历")
            scores["项目经历"] = project_score

            skills_list = [s.strip() for s in skills.split(",") if s.strip()]
            if len(skills_list) >= 5:
                skill_score = 90
                suggestions.append(f"✅ 技能关键词 {len(skills_list)} 个")
            elif len(skills_list) >= 3:
                skill_score = 70
                suggestions.append(f"✅ 技能关键词 {len(skills_list)} 个")
            else:
                skill_score = 50
                suggestions.append("❌ 技能少于3个")
            scores["技能丰富度"] = skill_score

            eval_len = len(self_eval)
            if eval_len > 50:
                eval_score = 85
                suggestions.append("✅ 自我评价较充实")
            elif eval_len > 20:
                eval_score = 65
                suggestions.append("⚠️ 自我评价偏短")
            else:
                eval_score = 40
                suggestions.append("❌ 自我评价过于简短")
            scores["自我评价"] = eval_score

            clear_score = 90 if target else 30
            if target:
                suggestions.append(f"🎯 目标职位明确：{target}")
            else:
                suggestions.append("❌ 目标职位未填写")
            if salary: clear_score += 5
            if location: clear_score += 5
            scores["职业清晰度"] = min(100, clear_score)

            total_score = int(np.mean(list(scores.values())))
            st.session_state.resume_score = total_score

            st.markdown("### 📊 简历分析报告")
            st.markdown(f"**综合评分：{total_score}/100**")
            st.markdown("**分项评分：**")
            for key, val in scores.items():
                st.write(f"- {key}：{val}/100")
            st.markdown("**改进建议：**")
            for sug in suggestions:
                st.write(f"- {sug}")
            st.markdown("**优化技巧：**")
            st.markdown("- 使用STAR法则描述工作/项目成果")
            st.markdown("- 针对职位定制简历，突出技能关键词")
            st.markdown("- 量化成果（如“提升效率30%）")

# ================= 4. 面试与规划（含完整职业规划引擎） =================
with tab4:
    st.markdown("<h2>🎤 AI 模拟面试</h2>", unsafe_allow_html=True)
    questions = [
        "请做一个简短的自我介绍。",
        "你为什么选择这个行业/岗位？",
        "你为什么离开上一份工作？",
        "你对未来5年的职业规划是什么？",
        "你理想的工作环境是怎样的？",
        "你找工作最看重什么？",
        "你希望从这份工作中获得什么？",
        "你如何看待成功？",
        "你如何定义自己的职业价值？",
        "你如何看待这份工作的挑战？",
        "你为什么认为自己适合这个职位？",
        "你对公司有什么了解？",
        "你如何看待加班？",
        "你愿意出差或异地工作吗？",
        "你还有什么问题想问我们？"
    ]
    if st.button("随机抽取题目"):
        st.session_state.interview_question = random.choice(questions)
    if 'interview_question' in st.session_state:
        st.markdown(f"**题目：** {st.session_state.interview_question}")
        answer = st.text_area("你的回答", height=150)
        if st.button("提交回答（AI评估）"):
            if len(answer) < 10:
                st.warning("请先输入你的回答内容")
            else:
                words = len(answer)
                sentences = answer.count('。') + answer.count('！') + answer.count('？') + answer.count('.')
                paragraphs = answer.count('\n') + 1
                keywords = ["首先", "其次", "最后", "第一", "第二", "例如", "具体来说", "我认为", "我的观点", "项目",
                            "团队", "结果", "挑战", "解决", "学习", "成长", "合作", "领导", "责任"]
                found = sum(1 for kw in keywords if kw in answer)
                keyword_score = min(20, found * 1.5)
                if paragraphs >= 3 and sentences >= 6:
                    structure_score = 30
                elif paragraphs >= 2 and sentences >= 4:
                    structure_score = 20
                else:
                    structure_score = 10
                if words > 250:
                    content_score = 30
                elif words > 120:
                    content_score = 20
                else:
                    content_score = 10
                case_keywords = ["项目", "经历", "任务", "挑战", "团队", "客户", "解决"]
                case_count = sum(1 for kw in case_keywords if kw in answer)
                case_score = 20 if case_count >= 3 else 10 if case_count >= 1 else 5
                positive_words = ["自信", "成功", "积极", "解决", "学习", "成长"]
                pos_count = sum(1 for pw in positive_words if pw in answer)
                positive_score = min(10, pos_count * 2)
                total = content_score + structure_score + keyword_score + case_score + positive_score
                total = min(100, total)
                st.session_state.interview_score = total
                st.markdown(f"**综合评分：{total}/100**")
                st.markdown(f"**分项评估：**")
                st.write(f"- 内容充实度：{content_score}/30 (字数 {words})")
                st.write(f"- 逻辑结构：{structure_score}/30 (段落 {paragraphs}, 句子 {sentences})")
                st.write(f"- 关键词运用：{keyword_score}/20")
                st.write(f"- 案例具体性：{case_score}/20")
                st.write(f"- 自信积极度：{positive_score}/10")
                if total >= 85:
                    st.success("优秀！回答充分，结构清晰，内容丰富。")
                elif total >= 70:
                    st.info("良好！回答基本完整，可增加细节。")
                elif total >= 55:
                    st.warning("一般，建议丰富内容，加强逻辑。")
                else:
                    st.error("需改进，建议详细阐述，增加具体事例。")

    st.markdown("---")
    st.markdown("<h2>🗺️ 职业规划路径</h2>", unsafe_allow_html=True)
    target_plan = st.text_input("输入目标职位（如：数据分析师）")
    if st.button("生成发展路径"):
        if not target_plan:
            st.warning("请输入目标职位")
        else:
            keywords = [kw.strip() for kw in re.split(r'[、，, ]', target_plan) if kw.strip()]
            skill_map = {
                "AI": "机器学习、深度学习、自然语言处理、计算机视觉",
                "训练": "数据预处理、模型训练、超参数调优、模型评估",
                "提示词": "提示工程、LLM原理、RAG、API调用、评估方法",
                "产品": "产品设计、需求分析、项目管理、数据分析、用户研究",
                "开发": "编程语言（Java/Python）、框架（Spring Boot/Django）、数据库、微服务",
                "前端": "HTML5、CSS3、JavaScript、React/Vue、TypeScript、性能优化",
                "后端": "Java/Python/Go、Spring Boot/Django、MySQL/PostgreSQL、Redis、微服务",
                "测试": "测试理论、自动化测试（Selenium/JMeter）、性能测试、安全测试",
                "运维": "Linux、网络配置、监控工具（Zabbix/Prometheus）、自动化运维（Ansible）",
                "网络": "TCP/IP、路由交换、网络安全、网络规划",
                "销售": "销售技巧、客户关系管理、谈判策略、市场分析",
                "市场": "市场调研、品牌策划、数字营销（SEO/SEM）、内容创作",
                "人力": "招聘、培训、绩效管理、薪酬福利、员工关系、劳动法",
                "HR": "招聘、培训、绩效管理、薪酬福利、员工关系、劳动法",
                "财务": "会计、财务分析、审计、税务、风险管理",
                "会计": "账务处理、财务报表、税务申报、审计流程",
                "律师": "法律检索、合同起草、诉讼流程、合规审查",
                "法务": "法律检索、合同起草、诉讼流程、合规审查",
                "教师": "课程设计、教学方法、学生评估、教育心理学",
                "培训": "课程开发、培训实施、效果评估、教学设计",
                "设计": "设计工具（Figma/Sketch）、UI/UX设计、设计思维",
                "UI": "用户界面设计、设计系统、原型制作",
                "UX": "用户体验研究、交互设计、可用性测试",
                "咨询": "战略分析、行业研究、数据收集、报告撰写",
                "顾问": "战略分析、行业研究、数据收集、报告撰写",
                "翻译": "笔译、口译、本地化、翻译工具（Trados）",
                "英语": "笔译、口译、本地化、翻译工具（Trados）",
                "银行": "银行业务、金融产品、风险控制、客户关系管理",
                "金融": "金融产品、风险控制、投资分析、理财规划",
                "建筑": "建筑设计、施工管理、工程制图（CAD）、结构分析",
                "土木": "结构设计、施工管理、工程制图（CAD）、材料力学",
                "监理": "工程监理、质量控制、进度管理、合同管理",
                "医生": "临床诊疗、医学研究、病历书写、医患沟通",
                "护士": "临床护理、急救技能、病历记录、医患沟通",
                "药师": "药物调配、药品管理、用药指导、药学咨询",
                "公务员": "公文写作、政策分析、行政管理、公共服务",
                "事业单位": "公文写作、政策分析、行政管理、公共服务",
                "创意": "创意思维、文案写作、视觉传达、内容策划",
                "文案": "创意思维、文案写作、视觉传达、内容策划",
                "游戏": "游戏设计、策划、开发（Unity/Unreal）、美术设计",
                "音乐": "音乐制作、作曲编曲、音频工程、乐器演奏",
                "二手房": "房产政策、交易流程、税费计算、客户谈判",
                "人力资源": "招聘、培训、绩效管理、薪酬福利、员工关系"
            }
            collected_skills = set()
            for kw in keywords:
                if kw in skill_map:
                    for skill in skill_map[kw].split('、'):
                        collected_skills.add(skill)
            if not collected_skills:
                collected_skills = {
                    f"与{target_plan}相关的专业知识",
                    f"{target_plan}领域的实操技能",
                    f"{target_plan}项目管理能力",
                    f"{target_plan}行业法规与标准"
                }
            projects = [
                f"参与一个{target_plan}相关的实际项目，了解全流程",
                f"独立负责{target_plan}项目中的一个模块",
                f"主导一个{target_plan}项目的完整实施"
            ]
            certificates = [
                f"{target_plan}行业初级认证",
                f"{target_plan}行业中级认证",
                f"{target_plan}专家级认证"
            ]
            soft_skills = ["沟通能力", "团队协作", "问题解决", "学习能力", "时间管理"]
            challenges = [
                f"{target_plan}行业快速变化，需持续学习",
                f"复杂{target_plan}问题的高效解决",
                f"多任务并行处理能力"
            ]
            resources = [
                f"{target_plan}行业入门书籍",
                f"{target_plan}领域在线课程（如Coursera、Udemy）",
                f"{target_plan}相关专业社群和论坛"
            ]
            year1_tasks = [
                f"深入了解{target_plan}岗位的核心职责和行业背景。",
                f"学习并掌握{target_plan}所需的基础工具和软件。",
                f"参与团队日常工作，协助完成{target_plan}相关的基础任务。",
                f"建立良好的人际关系，适应{target_plan}领域的工作节奏。",
                f"完成试用期考核，掌握{target_plan}岗位的基本流程。"
            ]
            year2_3_tasks = [
                f"独立承担{target_plan}岗位中的核心任务，如{list(collected_skills)[0] if collected_skills else '具体业务'}。",
                f"提升{target_plan}专业能力，解决工作中遇到的复杂问题。",
                f"参与项目协作，在{target_plan}项目中发挥关键作用。",
                f"开始指导新入职的{target_plan}岗位实习生。",
                f"考取{target_plan}行业的相关职业资格证书。"
            ]
            year4_5_tasks = [
                f"成为{target_plan}领域的业务骨干或团队管理者。",
                f"主导{target_plan}相关项目的规划与执行，带领团队完成目标。",
                f"在{target_plan}行业内建立自己的专业影响力。",
                f"根据个人兴趣，选择管理或专业深度发展方向。",
                f"制定个人职业品牌策略，拓展{target_plan}领域的职业机会。"
            ]
            plan = f"📌 针对【{target_plan}】的5年职业发展路径\n\n"
            plan += f"🎯 核心能力画像：\n"
            plan += f"• 专业技能：{', '.join(collected_skills)}\n"
            plan += f"• 典型项目：{projects[0]}；{projects[1]}；{projects[2]}\n"
            plan += f"• 推荐证书：{certificates[0]}、{certificates[1]}、{certificates[2]}\n"
            plan += f"• 软技能：{', '.join(soft_skills)}\n"
            plan += f"• 常见挑战：{'; '.join(challenges)}\n"
            plan += f"• 学习资源：{'; '.join(resources)}\n\n"
            plan += f"🔹 第1年（适应期） —— 目标：胜任基础工作\n"
            for i, task in enumerate(year1_tasks, 1):
                plan += f"  {i}. {task}\n"
            plan += "\n"
            plan += f"🔹 第2-3年（成长期） —— 目标：成为团队骨干\n"
            for i, task in enumerate(year2_3_tasks, 1):
                plan += f"  {i}. {task}\n"
            plan += "\n"
            plan += f"🔹 第4-5年（成熟期） —— 目标：成为专家或管理者\n"
            for i, task in enumerate(year4_5_tasks, 1):
                plan += f"  {i}. {task}\n"
            plan += "\n"
            plan += f"📚 学习建议：持续跟踪{target_plan}领域的前沿动态，每年至少参加一次行业培训或交流活动，定期更新个人知识体系。\n"
            plan += "\n💡 关键提醒：每季度进行一次职业复盘，根据市场变化和个人兴趣调整发展方向。"
            st.session_state.plan_result = plan
            st.markdown(plan)

# ================= 5. 综合报告 =================
with tab5:
    st.markdown("<h2>📋 综合报告</h2>", unsafe_allow_html=True)
    if st.button("生成/刷新综合报告"):
        report = "=" * 50 + "\n"
        report += "📋 个人整体职业分析报告\n"
        report += f"生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        report += "=" * 50 + "\n\n"
        if st.session_state.quiz_result:
            report += "【1. 职业兴趣测评（基于霍兰德RIASEC理论）】\n"
            report += st.session_state.quiz_result + "\n\n"
        else:
            report += "【1. 职业兴趣测评】尚未完成。\n\n"
        if st.session_state.resume_score:
            report += "【2. 简历优化分析】\n"
            report += f"📊 综合评分：{st.session_state.resume_score}/100\n"
            report += "📌 主要建议：请参考简历分析报告。\n\n"
        else:
            report += "【2. 简历优化分析】尚未完成。\n\n"
        if st.session_state.interview_score:
            report += "【3. 面试能力评估】\n"
            report += f"📊 面试评分：{st.session_state.interview_score}/100\n"
            report += "📌 评估摘要：请查看面试评估报告。\n\n"
        else:
            report += "【3. 面试能力评估】尚未完成。\n\n"
        if st.session_state.plan_result:
            report += "【4. 职业规划路径】\n"
            report += st.session_state.plan_result + "\n"
        else:
            report += "【4. 职业规划路径】尚未生成。\n"
        report += "\n" + "=" * 50 + "\n"
        report += "🔍 个人优劣势分析\n"
        if st.session_state.holland_type:
            holland = st.session_state.holland_type
            strengths = []
            weaknesses = []
            type_desc = {
                'R': '动手能力强，擅长操作和执行',
                'I': '善于思考分析，逻辑严密',
                'A': '富有创意，表达能力强',
                'S': '善于沟通，乐于助人',
                'E': '领导力强，善于说服和影响他人',
                'C': '细致严谨，善于处理数据和流程'
            }
            for code in holland:
                strengths.append(type_desc.get(code, ''))
            strengths = [s for s in strengths if s]
            if strengths:
                report += "• 优势：\n  " + "；".join(strengths) + "\n"
            else:
                report += "• 优势：未充分评估，建议完成兴趣测评。\n"
            if st.session_state.resume_score and st.session_state.resume_score < 70:
                weaknesses.append("简历质量有待提升，建议优化工作经历描述和技能关键词。")
            if st.session_state.interview_score and st.session_state.interview_score < 70:
                weaknesses.append("面试表达能力需要加强，建议多练习STAR法则。")
            if not weaknesses:
                weaknesses.append("无明显短板，但可进一步挖掘潜力。")
            report += "• 劣势：\n  " + "；".join(weaknesses) + "\n"
        else:
            report += "• 优势/劣势分析：请先完成职业兴趣测评。\n"
        report += "\n💡 副业建议\n"
        if st.session_state.holland_type:
            h = st.session_state.holland_type
            side_jobs = []
            if 'S' in h:
                side_jobs.append("教育/培训类（如家教、在线课程辅导）")
            if 'A' in h:
                side_jobs.append("创意类（如写作、设计、摄影）")
            if 'E' in h:
                side_jobs.append("销售/咨询类（如微商、顾问）")
            if 'I' in h:
                side_jobs.append("知识类（如技术博客、数据标注）")
            if 'R' in h:
                side_jobs.append("手工/技术类（如维修、定制）")
            if 'C' in h:
                side_jobs.append("行政/财务类（如代理记账、资料整理）")
            if side_jobs:
                report += "根据你的兴趣倾向，适合的副业方向包括：\n"
                for job in side_jobs:
                    report += f"  • {job}\n"
            else:
                report += "建议先完成职业兴趣测评以获得精准建议。\n"
        else:
            report += "建议先完成职业兴趣测评以获得副业建议。\n"
        report += "\n📌 发展路线指导\n"
        if st.session_state.holland_type:
            h = st.session_state.holland_type
            if 'E' in h or 'S' in h:
                report += "• 管理路线：你的性格中具有领导或协调特质，适合走管理路线。建议：\n"
                report += "  - 提升沟通和团队协作能力，学习项目管理（PMP）。\n"
                report += "  - 争取带领小团队的机会，积累管理经验。\n"
                report += "  - 学习战略思维和决策分析。\n"
            elif 'I' in h or 'R' in h:
                report += "• 技术深耕路线：你倾向于钻研技术或操作，适合成为领域专家。建议：\n"
                report += "  - 持续学习前沿技术，考取高级专业认证。\n"
                report += "  - 参与开源项目或技术社区，建立个人影响力。\n"
                report += "  - 深耕垂直领域，成为不可替代的技术骨干。\n"
            else:
                report += "• 综合路线：根据你的兴趣组合，建议在技术和管理间寻找平衡，逐步向架构师或技术经理发展。\n"
        else:
            report += "建议先完成职业兴趣测评，以获取更准确的发展路线建议。\n"
        report += "\n" + "=" * 50 + "\n"
        report += "💡 综合发展建议：\n"
        if st.session_state.holland_type:
            report += f"• 根据霍兰德代码 {st.session_state.holland_type}，建议优先选择与之匹配的职业方向。\n"
        if st.session_state.resume_score and st.session_state.resume_score < 70:
            report += "• 简历评分偏低，建议重点优化工作经历和技能描述。\n"
        if st.session_state.interview_score and st.session_state.interview_score < 70:
            report += "• 面试能力有待提高，建议多练习STAR法则。\n"
        report += "• 持续学习行业知识，保持竞争力。\n"
        report += "• 制定年度目标，定期复盘，动态调整职业路径。\n"
        st.text(report)