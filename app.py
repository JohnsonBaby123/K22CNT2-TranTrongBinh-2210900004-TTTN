from flask import Flask, render_template

print(">>> APP ĐANG ĐƯỢC CHẠY <<<")

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/gioi-thieu")
def gioi_thieu():
    return render_template("gioi-thieu.html")

@app.route("/dich-vu")
def dich_vu():
    return render_template("dich-vu.html")

@app.route("/tin-tuc")
def tin_tuc():
    return render_template("tin-tuc.html")

@app.route("/tuyen-dung")
def tuyen_dung():
    return render_template("tuyen-dung.html")

@app.route("/lien-he")
def lien_he():
    return render_template("lien-he.html")

@app.route("/admin")
def admin():
    return render_template("admin.html")

@app.route("/admin/danh-muc")
def admin_danh_muc():
    return render_template("admin-danh-muc.html")

if __name__ == "__main__":
    app.run(debug=True)
