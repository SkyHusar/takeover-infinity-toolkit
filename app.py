#!/usr/bin/env python3
import os
import subprocess
from flask import Flask, render_template, request, jsonify

from config import Config
from ai_planner import AIPlanner

app = Flask(__name__, static_folder=Config.WEB_STATIC_DIR, template_folder=Config.WEB_TEMPLATE_DIR)

def get_tools_list():
    """Get a list of available tool scripts from the modules directory."""
    tools = []
    if os.path.exists(Config.MODULE_DIR):
        for filename in os.listdir(Config.MODULE_DIR):
            if filename.endswith('.py'):
                tools.append(filename[:-3])  # Remove .py extension
    return sorted(tools)

@app.route('/')
def index():
    """Render the main page with a list of available tools."""
    tools = get_tools_list()
    return render_template('index.html', tools=tools)

@app.route('/run_tool', methods=['POST'])
def run_tool():
    """Execute a selected tool and return its output."""
    data = request.json
    tool_name = data.get('tool_name')
    target = data.get('target')

    if not tool_name or not target:
        return jsonify({'error': 'Tool name and target are required'}), 400

    log_file = Config.OPERATION_LOG_FILE
    tool_path = os.path.join(Config.MODULE_DIR, f"{tool_name}.py")

    if not os.path.exists(tool_path):
        return jsonify({'error': f'Tool not found: {tool_name}'}), 404

    try:
        cmd = f"python3 {tool_path} --target {target} --log {log_file}"
        output = subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.STDOUT)
        return jsonify({'output': output})
    except subprocess.CalledProcessError as e:
        error_message = f"Execution failed for {tool_name}:\n{e.output}"
        return jsonify({'error': error_message}), 500
    except Exception as e:
        return jsonify({'error': f"An unexpected error occurred: {str(e)}"}), 500

@app.route('/view_logs', methods=['GET'])
def view_logs():
    """Retrieve and display the contents of the operation log file."""
    log_file = Config.OPERATION_LOG_FILE
    if os.path.exists(log_file):
        with open(log_file, 'r') as f:
            logs = f.read()
        return jsonify({'logs': logs})
    else:
        return jsonify({'logs': 'No logs available yet.'})

@app.route('/plan_attack', methods=['POST'])
def plan_attack():
    """Generate a simulated attack plan using the AI Planner."""
    data = request.json
    target_description = data.get('target_description')

    if not target_description:
        return jsonify({'error': 'Target description is required'}), 400

    try:
        planner = AIPlanner()
        plan = planner.generate_plan(target_description)
        return jsonify(plan)
    except Exception as e:
        app.logger.error(f"Error in AI planner: {str(e)}")
        return jsonify({'error': f"An unexpected error occurred while generating the plan."}), 500

if __name__ == '__main__':
    # This block is for local development testing only.
    # In production, Gunicorn will be used as defined in the Procfile.
    app.run(host='0.0.0.0', port=8080, debug=True)