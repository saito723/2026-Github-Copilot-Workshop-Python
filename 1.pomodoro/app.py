
from flask import Flask
from routes import bp
import os

app = Flask(
	__name__,
	template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
	static_folder=os.path.join(os.path.dirname(__file__), 'static')
)
app.register_blueprint(bp)

if __name__ == '__main__':
	app.run(debug=True)
