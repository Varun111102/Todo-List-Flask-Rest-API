from flask import Flask, jsonify, request
import mysql.connector
from flask_cors import CORS


app = Flask(__name__)
CORS(app)
app.json.sort_keys = False 

def get_db_connection():
    return mysql.connector.connect(
        host="Host_Name",
        user="User_Name",
        password = "Type_Your_Password",
        database = "todo_db"
    )



@app.route('/task', methods = ['GET'])
def get_task():
    db_link = get_db_connection()
    sql_worker = db_link.cursor(dictionary=True)

    sql_worker.execute("SELECT * FROM tasks")
    my_tasks = sql_worker.fetchall()

    sql_worker.close()
    db_link.close()

    return jsonify({"FINAL-Task":"Complete Learning Flask api...",'Tasks':my_tasks})

@app.route("/task", methods = ["POST"])
def post_task():
    incoming_data = request.get_json()

    if not incoming_data or not incoming_data.get('title'):
        return jsonify({"Error" : "Task title is required !? "}), 400

    task_title = incoming_data.get('title')
    task_done = incoming_data.get('done',False)

    db_link = get_db_connection()
    sql_worker = db_link.cursor()

    sql_worker.execute("INSERT INTO tasks (title, done) VALUES (%s, %s)", (task_title, task_done))

    db_link.commit()

    created_id = sql_worker.lastrowid

    sql_worker.close()
    db_link.close()

    return jsonify({
        "Message" : "Task Added",
        "id" : created_id,
        "title" : task_title,
        "done" : task_done
    }),201

@app.route("/task/<int:task_id>", methods = ["PUT"])
def  update_task(task_id):
    incoming_data = request.get_json()

    if not incoming_data or not incoming_data.get("title"):
        return jsonify({"Error":"Bad Request"}), 400

    new_title = incoming_data.get("title")
    new_done = incoming_data.get("done",False)
    

    db_link = get_db_connection()
    sql_worker = db_link.cursor()

    sql_worker.execute("UPDATE tasks SET title = %s, done = %s WHERE id = %s", (new_title, new_done, task_id))

    db_link.commit()

    sql_worker.close()
    db_link.close()


    return jsonify(
        {"Message":f"Task {task_id} updated",
         "id":task_id,
         "Title":new_title,
         "done":new_done
         
        }

    )    

@app.route("/task/<int:task_id>", methods = ["DELETE"])
def delete_task(task_id):

    db_link = get_db_connection()
    sql_worker = db_link.cursor()

    sql_worker.execute("DELETE FROM tasks WHERE id = %s",(task_id,))

    db_link.commit()

    sql_worker.close()
    db_link.close()

    return jsonify({
        "Message": f"Task {task_id} deleted!!!"
    })



if __name__ == "__main__":
    app.run(debug = True)

