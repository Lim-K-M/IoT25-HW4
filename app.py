from atexit import register

from flask import Flask, redirect, render_template, url_for
import RPi.GPIO as GPIO


app = Flask(__name__)

LED_PINS = {
    1: 23,
    2: 24,
}


def setup_gpio():
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)
    for pin in LED_PINS.values():
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)


def cleanup_gpio():
    GPIO.cleanup()


def get_led_states():
    states = {}
    for led_id, pin in LED_PINS.items():
        states[led_id] = GPIO.input(pin) == GPIO.HIGH
    return states


@app.route("/")
def index():
    return render_template("main.html", led_states=get_led_states())


@app.route("/led/<int:led_id>/<action>", methods=["POST"])
def control_led(led_id, action):
    if led_id in LED_PINS and action in ("on", "off"):
        value = GPIO.HIGH if action == "on" else GPIO.LOW
        GPIO.output(LED_PINS[led_id], value)
    return redirect(url_for("index"))


setup_gpio()
register(cleanup_gpio)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
