from flask import Flask, render_template, request
import qrcode
from io import BytesIO
import base64

app = Flask(__name__, template_folder="templates", static_folder="static")


def generate_qr(data: str, box_size: int = 10, border: int = 4, fill_color: str = "#000000", back_color: str = "#ffffff") -> bytes:
    qr = qrcode.QRCode(border=border, box_size=box_size)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf.read()


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", image_data=None)


@app.route("/generate", methods=["POST"])
def generate():
    data = request.form.get("data", "")
    if not data:
        return render_template("index.html", error="Please provide text to encode", image_data=None)

    try:
        box_size = int(request.form.get("box_size", 10))
    except ValueError:
        box_size = 10

    try:
        border = int(request.form.get("border", 4))
    except ValueError:
        border = 4

    fill_color = request.form.get("fill_color", "#000000") or "#000000"
    back_color = request.form.get("back_color", "#ffffff") or "#ffffff"

    png = generate_qr(data, box_size=box_size, border=border, fill_color=fill_color, back_color=back_color)
    b64 = base64.b64encode(png).decode("ascii")
    uri = "data:image/png;base64," + b64
    return render_template("index.html", image_data=uri, data=data, box_size=box_size, border=border, fill_color=fill_color, back_color=back_color)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8082, debug=True)
