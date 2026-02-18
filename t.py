import graphviz

# Create a new directed graph
dot = graphviz.Digraph(comment="MARS Architecture", format="png")

# Set graph attributes for professional, readable look
dot.attr(
    rankdir="TB",
    splines="ortho",
    nodesep="0.5",
    ranksep="0.8",
    fontname="Helvetica",
    fontsize="12",
)
dot.attr(
    "node", shape="box", style="filled,rounded", fontname="Helvetica", fontsize="11"
)
dot.attr("edge", fontname="Helvetica", fontsize="9")

# Color palette - Material Design inspired complementary colors
color_user = "#E3F2FD"  # Light Blue
color_strategic = "#F3E5F5"  # Light Purple
color_queue = "#E0F7FA"  # Light Cyan
color_execution = "#FFF9C4"  # Light Yellow
color_review = "#FFEBEE"  # Light Red/Pink
color_persist = "#ECEFF1"  # Light Grey

border_user = "#1565C0"
border_strategic = "#7B1FA2"
border_queue = "#006064"
border_execution = "#F9A825"
border_review = "#C62828"
border_persist = "#455A64"

text_color = "#212121"

# === LAYER 1: User Ingress ===
with dot.subgraph(name="cluster_0") as c:
    c.attr(
        label="User Ingress Layer",
        style="filled",
        color=border_user,
        fillcolor=color_user,
        fontcolor=text_color,
    )
    c.node("User", "User", shape="oval", fillcolor="white", color=border_user)
    c.node("BossHttp", "BossHttpServer\nHTTP API", fillcolor="white", color=border_user)
    c.node(
        "BossAgent",
        "AdvancedBossAgent\nOrchestrator\nNO LLM Logic",
        fillcolor="white",
        color=border_user,
    )

# === LAYER 2: Strategic Intelligence (Tier 1) ===
with dot.subgraph(name="cluster_1") as c:
    c.attr(
        label="Strategic Intelligence Layer - Tier 1 LLM (Large Context, High Reasoning [GPT-5 HR, OPUS Thinking])\nSingle Source of Truth",
        style="filled",
        color=border_strategic,
        fillcolor=color_strategic,
        fontcolor=text_color,
    )
    c.node(
        "TaskProc",
        "TaskProcessor\nCentralized Planner",
        fillcolor="white",
        color=border_strategic,
        penwidth="2",
    )
    c.node(
        "Decomp",
        "Decomposer\nGoal to Subtasks",
        fillcolor="white",
        color=border_strategic,
    )
    c.node(
        "ToolBind",
        "ToolBinder\nSelects Minimal Tool Chain for Subtask\n~75-90pct Context Reduction (dependent on tool list)",
        fillcolor="white",
        color=border_strategic,
    )
    c.node(
        "LLM_S",
        "Strategic LLM - Highest Cost",
        shape="cylinder",
        fillcolor="white",
        color=border_strategic,
    )

# === LAYER 3: Task Queue ===
with dot.subgraph(name="cluster_2") as c:
    c.attr(
        label="Task Queue Layer",
        style="filled",
        color=border_queue,
        fillcolor=color_queue,
        fontcolor=text_color,
    )
    c.node("UTM", "UnifiedTaskManager", fillcolor="white", color=border_queue)
    c.node(
        "Redis",
        "Redis\nZSET Priority Queue",
        shape="cylinder",
        fillcolor="white",
        color=border_queue,
    )

# === LAYER 4: Execution (Tier 2) ===
with dot.subgraph(name="cluster_3") as c:
    c.attr(
        label="Worker Execution Layer - Tier 2 LLM\nTrust-Based, Parallel",
        style="filled",
        color=border_execution,
        fillcolor=color_execution,
        fontcolor=text_color,
    )
    c.node(
        "Worker",
        "SwarmWorker\nStateless Executor",
        fillcolor="white",
        color=border_execution,
    )
    c.node(
        "FilteredAgent",
        "Filtered Agent\nLow Cognitive Load (2-5 tools)",
        fillcolor="white",
        color=border_execution,
    )
    c.node(
        "ParamGen",
        "Parameter Gen\nSchema to Literal",
        fillcolor="white",
        color=border_execution,
    )
    c.node(
        "LLM_T",
        "Tactical LLM, Tool Accuracy Paramount (eg: Qwen3-32b, GPT-OSS)\nT\nLow Cost Tier",
        shape="cylinder",
        fillcolor="white",
        color=border_execution,
    )

# === LAYER 5: Review (Tier 3) ===
with dot.subgraph(name="cluster_4") as c:
    c.attr(
        label="Review Layer - Tier 3 LLM\nQuality Assurance",
        style="filled",
        color=border_review,
        fillcolor=color_review,
        fontcolor=text_color,
    )
    c.node("RevProc", "ReviewProcessor", fillcolor="white", color=border_review)
    c.node("GitDiff", "Git Diff Analysis", fillcolor="white", color=border_review)
    c.node(
        "Decision",
        "Approved?\nY/N",
        shape="diamond",
        fillcolor="white",
        color=border_review,
    )
    c.node(
        "LLM_R",
        "Review LLM\nLarge Context Model (eg: Gemini Flash, Grok Fast) Medium Cost Tier",
        shape="cylinder",
        fillcolor="white",
        color=border_review,
    )

# === LAYER 6: Persistence ===
with dot.subgraph(name="cluster_5") as c:
    c.attr(
        label="Persistence and Audit",
        style="filled",
        color=border_persist,
        fillcolor=color_persist,
        fontcolor=text_color,
    )
    c.node(
        "GitStore",
        "GitArtifactStorage\nAtomic Commits",
        shape="cylinder",
        fillcolor="white",
        color=border_persist,
    )
    c.node(
        "Postgres",
        "PostgreSQL\nAudit Log",
        shape="cylinder",
        fillcolor="white",
        color=border_persist,
    )

# === FLOW CONNECTIONS ===

# User Ingress
dot.edge("User", "BossHttp", label="POST /submit")
dot.edge("BossHttp", "BossAgent", label="Delegate")

# Strategic Planning
dot.edge("BossAgent", "TaskProc", label="process_goal()")
dot.edge("TaskProc", "Decomp")
dot.edge("Decomp", "LLM_S", label="Strategic Call")
dot.edge("LLM_S", "Decomp", label="Subtasks", style="dashed")
dot.edge("Decomp", "ToolBind", label="Subtask Data")
dot.edge("ToolBind", "LLM_S", label="Select Tools")
dot.edge("LLM_S", "ToolBind", label="Tool List", style="dashed")
dot.edge("ToolBind", "TaskProc", label="ExecutableTask")

# Queueing
dot.edge("TaskProc", "UTM", label="Enqueue")
dot.edge("UTM", "Redis")

# Execution
dot.edge("Redis", "Worker", label="ZPOPMAX")
dot.edge("Worker", "FilteredAgent", label="Create Agent")
dot.edge("FilteredAgent", "ParamGen")
dot.edge("ParamGen", "LLM_T", label="Tactical Call")
dot.edge("LLM_T", "ParamGen", label="Literal Params", style="dashed")
dot.edge("ParamGen", "GitStore", label="Execute")

# Git Integration
dot.edge("GitStore", "Worker", label="Commit SHA")
dot.edge("Worker", "UTM", label="Result")

# Review Loop
dot.edge("UTM", "RevProc", label="Pending Review")
dot.edge("RevProc", "GitDiff")
dot.edge("GitDiff", "LLM_R", label="Code Diff")
dot.edge("LLM_R", "Decision", label="Review Result")

# Decision Paths
dot.edge("Decision", "BossAgent", label="Approved")
dot.edge("Decision", "TaskProc", label="Needs Revision", style="dashed", color="red")

# Audit Logging
dot.edge("LLM_S", "Postgres", style="dotted", color="grey")
dot.edge("LLM_T", "Postgres", style="dotted", color="grey")
dot.edge("LLM_R", "Postgres", style="dotted", color="grey")

# Render the graph
dot.render("mars_architecture_refined", cleanup=True)

print("Diagram generated successfully!")
print("File saved as: mars_architecture_refined.png")
