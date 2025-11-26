from flask import Flask, render_template, request, session, redirect, url_for, flash
from database import get_db, close_db

app = Flask(__name__, template_folder="templates")
# use a constant secret key for local testing; change to a secure random value in production
app.secret_key = "replace_this_with_a_random_secret_for_local_dev"

# close DB automatically after request
app.teardown_appcontext(close_db)


@app.route("/")
def home():
    # show the home page (user clicks Start -> goes to /login)
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        if not username:
            username = "Guest"
        session["username"] = username
        return redirect(url_for("quiz"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("home"))


@app.route("/quiz")
def quiz():
    # require a username in session
    if not session.get("username"):
        return redirect(url_for("login"))
    return render_template("quiz.html", username=session.get("username"))


@app.route("/result", methods=["POST"])
def result():
    """
    Collect answers -> compute trait scores -> compute career scores -> save result -> show result + top traits
    """
    username = session.get("username", "Guest")
    # collect 12 answers safely (empty string when not provided)
    answers = [request.form.get(f"q{i}", "") for i in range(1, 13)]

    # ---------- TRAIT MAPPING ----------
    # map each possible answer value to one or more personality traits
    traits_mapping = {
        "coding": ["logical", "tech-minded", "problem-solving"],
        "logic": ["logical", "analytical"],
        "tech": ["tech-minded", "problem-solving"],
        "build": ["logical", "problem-solving"],

        "debug": ["detail-oriented", "problem-solving"],
        "analysis": ["analytical", "research-driven"],

        "design": ["creative", "visual-thinking"],
        "visual": ["creative", "imaginative"],
        "creativity": ["creative"],
        "creativity2": ["creative", "imaginative"],
        "creative": ["creative", "imaginative"],
        "draw": ["visual-thinking", "creative"],
        "aesthetic": ["visual-thinking"],

        "management": ["leadership", "organized"],
        "team": ["social", "leadership"],
        "leadership": ["leadership", "organized"],
        "guide": ["leadership", "social"],
        "planning": ["organized", "detail-oriented"],
        "decision": ["leadership", "risk-aware"],
        "social": ["social", "communication"],
        "support": ["social", "empathetic"],
    }

    # ---------- CALCULATE TRAIT SCORES ----------
    traits_scores = {}
    for ans in answers:
        ans_norm = (ans or "").strip().lower()
        if ans_norm in traits_mapping:
            for trait in traits_mapping[ans_norm]:
                traits_scores[trait] = traits_scores.get(trait, 0) + 1

    # ---------- CAREER REQUIREMENTS (5 careers) ----------
    career_trait_requirements = {
        "Software Developer": ["logical", "tech-minded", "problem-solving", "detail-oriented"],
        "UI/UX Designer": ["creative", "imaginative", "visual-thinking"],
        "Project Manager": ["leadership", "organized", "social"],
        "Data Scientist": ["analytical", "logical", "research-driven"],
        "Cybersecurity Analyst": ["detail-oriented", "risk-aware", "logical"],
    }

    # ---------- SCORE EACH CAREER ----------
    career_scores = {}
    for career, required_traits in career_trait_requirements.items():
        score = 0
        for trait in required_traits:
            score += traits_scores.get(trait, 0)
        career_scores[career] = score

    # ---------- HANDLE TIES & edge cases ----------
    # If all career scores are zero (no recognized answers), fallback to Undecided
    if all(v == 0 for v in career_scores.values()):
        recommended_career = "Undecided — try the quiz again!"
    else:
        # choose the career with the highest score
        # In case of ties, max() picks the first max; you can improve tie-breaking later.
        recommended_career = max(career_scores, key=career_scores.get)

    # ---------- TOP PERSONALITY TRAITS ----------
    # Sort trait keys by score desc and pick top 3 (if available)
    top_traits = sorted(traits_scores, key=traits_scores.get, reverse=True)[:3]

    # ---------- SAVE TO DATABASE ----------
    db = get_db()
    cursor = db.cursor()
    cursor.execute("""
        INSERT INTO results (
            username, q1, q2, q3, q4, q5, q6,
            q7, q8, q9, q10, q11, q12,
            career
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, [username] + answers + [recommended_career])
    db.commit()

    # ---------- RENDER RESULT PAGE ----------
    return render_template(
        "result.html",
        career=recommended_career,
        traits=top_traits,
        username=username
    )


@app.route("/dashboard")
def dashboard():
    # debug log in console to inspect session while testing
    print("DEBUG /dashboard session:", dict(session))

    # require admin identity for dashboard access (simple approach)
    if session.get("username") != "admin":
        flash("Dashboard is for admin only. Login as 'admin' to view it.")
        return redirect(url_for("home"))

    db = get_db()
    cursor = db.cursor()

    # aggregated counts per career
    cursor.execute("SELECT career, COUNT(*) as count FROM results GROUP BY career")
    counts = cursor.fetchall()
    career_counts = {row["career"]: row["count"] for row in counts}

    # recent submissions (last 10)
    cursor.execute("SELECT id, username, career, created_at FROM results ORDER BY datetime(created_at) DESC LIMIT 10")
    recent = cursor.fetchall()

    # total submissions
    cursor.execute("SELECT COUNT(*) as total FROM results")
    total_row = cursor.fetchone()
    total_submissions = total_row["total"] if total_row else 0

    return render_template(
        "dashboard.html",
        career_counts=career_counts,
        recent=recent,
        total_submissions=total_submissions
    )


@app.route("/whoami")
def whoami():
    return f"session username = {session.get('username', '---not set---')}"


if __name__ == "__main__":
    app.run(debug=True)
