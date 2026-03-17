from flask import Flask, jsonify, render_template_string

app = Flask(__name__)
count = 0

HTML = """
<!DOCTYPE html>
<html>
<head><title>클릭 카운터</title></head>
<body style="text-align:center; margin-top:100px; font-family:sans-serif;">
    <h1>클릭 카운터</h1>
    <h2 id="count">0</h2>
    <button onclick="click_btn()" style="font-size:24px; padding:20px 40px;">click here</button>
    <script>
        async function click_btn() {
            const res = await fetch('/click', {method: 'POST'});
            const data = await res.json();
            document.getElementById('count').innerText = data.count;
        }
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/click", methods=["POST"])
def click():
    global count
    count += 1
    return jsonify(count=count)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)