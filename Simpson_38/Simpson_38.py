from flask import Flask, render_template, request
import math

app = Flask(__name__)

# Simpson's 3/8 Rule Function
def simpsons_38(f, a, b, n):

    h = (b - a) / n

    result = f(a) + f(b)

    steps = []

    for i in range(1, n):

        x = a + i * h
        fx = f(x)

        if i % 3 == 0:
            coefficient = 2
            result += 2 * fx
        else:
            coefficient = 3
            result += 3 * fx

        steps.append({
            "i": i,
            "x": round(x, 6),
            "fx": round(fx, 6),
            "coefficient": coefficient
        })

    result = result * (3 * h / 8)

    return round(result, 6), steps


@app.route("/", methods=["GET", "POST"])
def home():

    answer = None
    steps = []
    error = None

    if request.method == "POST":

        expression = request.form["function"]
        a = float(request.form["a"])
        b = float(request.form["b"])
        n = int(request.form["n"])

        # Validation
        if n % 3 != 0:
            error = "n must be divisible by 3"

        else:

            def f(x):
                allowed = {
                    "x": x,
                    "math": math
                }

                return eval(expression,
                            {"__builtins__": {}},
                            allowed)

            answer, steps = simpsons_38(f, a, b, n)

    return render_template(
        "index.html",
        answer=answer,
        steps=steps,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)