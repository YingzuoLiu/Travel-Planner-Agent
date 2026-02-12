# 🧠 User Value / Booking Intent Prediction Model 总结

## 🎯 1. 问题背景（Problem Framing）

在 LLM-based Travel Planning 系统中：

- 每次复杂规划都会触发高成本大模型调用
- 用户编辑次数多不一定代表高转化意图
- 盲目对所有用户使用大模型会导致成本失控

**因此我们需要解决的问题是：**

> 如何在保证转化率的前提下，动态控制 LLM 推理成本？

---

## 🎯 2. 核心思路

将问题建模为：

```
P(Booking | Current Session State)
```

也就是：

**在当前用户行为轨迹下，预测该用户在短时间内完成 booking 的概率。**

然后基于该概率进行：

- Dynamic routing
- Cost-aware inference allocation
- Multi-tier pipeline selection

---

## 🎯 3. 建模方式

### (1) 标签定义

- 若 session 在 N 分钟内成功 booking → `label = 1`
- 否则 → `label = 0`

### (2) 特征工程（Behavioral Signals）

#### 编辑行为特征

- `edit_count`
- `edits_per_minute`
- `repeated_component_edits`
- `budget_adjustment_frequency`

#### 价格与政策行为

- `cancellation_policy_click`
- `price_detail_view`
- `tax_breakdown_view`

#### 互动深度特征

- `session_duration`
- `time_since_last_edit`
- `plan_completion_status`

#### 结构特征

- `current_plan_cost / budget_ratio`
- `constraint_satisfaction_status`

---

## 🎯 4. 模型选择

可采用：

- **Logistic Regression**（可解释）
- **LightGBM / XGBoost**（非线性建模）
- 或 **Sequence-based model**（轨迹建模）

**模型输出：**

```
Booking Probability Score
```

---

## 🎯 5. Routing 机制（Dynamic Inference Allocation）

根据预测概率进行分层：

### High Intent
→ 使用完整大模型 Agent  
→ 支持多步规划 / replan

### Medium Intent
→ 中模型 + 限制工具调用

### Low Intent
→ 规则 + 模板生成  
→ 降低 LLM 使用频率

---

## 🎯 6. Hybrid Decision Design

为避免模型低估关键行为：

**加入规则增强层，例如：**

- `cancellation_policy_click` 触发 intent bonus
- rare but decisive signals override threshold

**构建：**

```
ML + Rule Hybrid Routing System
```

---

## 🎯 7. 商业价值

该系统可以：

- ✅ 提高 LLM ROI
- ✅ 降低无效推理成本
- ✅ 控制 monthly inference budget
- ✅ 提高高价值用户的转化率

### 核心思想是：

> **不同用户值得不同推理成本。**
