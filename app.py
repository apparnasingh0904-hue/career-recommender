from flask import Flask, render_template, request, redirect, url_for, session, flash
from database import get_db, close_db
import bcrypt
import os

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "fallback_local_key")

# Close DB after each request
app.teardown_appcontext(close_db)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "").strip()

        if not username or not password:
            flash("Please fill all fields!")
            return redirect("/register")

        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        db = get_db()
        try:
            db.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash)
            )
            db.commit()
        except Exception as e:
            print("REGISTER ERROR:", e)
            flash("Username already exists!")
            return redirect("/register")

        flash("Account created! Please login.")
        return redirect("/login")

    return render_template("register.html")

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "").strip()

        # ---------------- ADMIN LOGIN ----------------
        if username == "admin" and password == "admin123":
            session["username"] = "admin"
            return redirect("/dashboard")

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()

        if not user:
            flash("User not found. Please register first.")
            return redirect("/register")

        stored_hash = user["password_hash"]

        if bcrypt.checkpw(password.encode(), stored_hash):
            session["username"] = username
            return redirect("/quiz")

        flash("Incorrect password!")
        return redirect("/login")

    return render_template("login.html")

# ---------------- QUIZ ----------------
@app.route("/quiz")
def quiz():
    if "username" not in session:
        return redirect("/login")

    from logic.questions import questions, options

    return render_template(
        "quiz.html",
        username=session["username"],
        questions=questions,
        options=options
    )

# ---------------- RESULT ----------------
@app.route("/result", methods=["POST"])
def result():
    if "username" not in session:
        return redirect("/login")

    from logic.scoring import traits_mapping, career_trait_requirements

    answers = [request.form.get(f"q{i}", "") for i in range(1, 13)]

    # Trait scoring
    trait_score = {}
    for ans in answers:
        if ans in traits_mapping:
            for trait in traits_mapping[ans]:
                trait_score[trait] = trait_score.get(trait, 0) + 1

    # Career scoring
    career_scores = {
        career: sum(trait_score.get(t, 0) for t in needed)
        for career, needed in career_trait_requirements.items()
    }

    recommended = max(career_scores, key=career_scores.get)

    # Sort top traits
    sorted_traits = sorted(trait_score, key=trait_score.get, reverse=True)
    top_traits = sorted_traits[:3]

    # Save to DB
    db = get_db()
    db.execute("""
        INSERT INTO results (
            username, q1, q2, q3, q4, q5, q6,
            q7, q8, q9, q10, q11, q12, career
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, [session["username"]] + answers + [recommended])
    db.commit()

    return render_template(
        "result.html",
        username=session["username"],
        career=recommended,
        traits=top_traits
    )

# ---------------- ADMIN DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if session.get("username") != "admin":
        flash("Only admin can access the dashboard.")
        return redirect("/login")

    db = get_db()
    career_counts = db.execute(
        "SELECT career, COUNT(*) AS count FROM results GROUP BY career"
    ).fetchall()

    recent = db.execute(
        "SELECT * FROM results ORDER BY created_at DESC LIMIT 10"
    ).fetchall()

    total = db.execute("SELECT COUNT(*) AS total FROM results").fetchone()["total"]

    return render_template(
        "dashboard.html",
        career_counts=career_counts,
        recent=recent,
        total_submissions=total
    )

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
