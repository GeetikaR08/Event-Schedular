from flask import Flask, render_template, request, redirect
from db import get_db

app = Flask(__name__)

# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template('home.html')

# ---------------- EVENTS ----------------
@app.route('/events', methods=['GET','POST'])
def events():
    db = get_db()
    cur = db.cursor(dictionary=True)

    if request.method == 'POST':
        cur.execute(
            "INSERT INTO event(title,start_time,end_time) VALUES(%s,%s,%s)",
            (request.form['title'], request.form['start'], request.form['end'])
        )
        db.commit()

    cur.execute("SELECT * FROM event")
    events = cur.fetchall()
    return render_template('events.html', events=events)

@app.route('/edit_event/<int:id>', methods=['GET','POST'])
def edit_event(id):
    db = get_db()
    cur = db.cursor(dictionary=True)

    if request.method == 'POST':
        cur.execute(
            "UPDATE event SET title=%s,start_time=%s,end_time=%s WHERE event_id=%s",
            (request.form['title'], request.form['start'], request.form['end'], id)
        )
        db.commit()
        return redirect('/events')

    cur.execute("SELECT * FROM event WHERE event_id=%s", (id,))
    event = cur.fetchone()
    return render_template('edit_event.html', event=event)

@app.route('/delete_event/<int:id>')
def delete_event(id):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM event WHERE event_id=%s", (id,))
    db.commit()
    return redirect('/events')

# ---------------- RESOURCES ----------------
@app.route('/resources', methods=['GET','POST'])
def resources():
    db = get_db()
    cur = db.cursor(dictionary=True)

    if request.method == 'POST':
        cur.execute(
            "INSERT INTO resource(resource_name,resource_type) VALUES(%s,%s)",
            (request.form['name'], request.form['type'])
        )
        db.commit()

    cur.execute("SELECT * FROM resource")
    resources = cur.fetchall()
    return render_template('resources.html', resources=resources)

@app.route('/edit_resource/<int:id>', methods=['GET','POST'])
def edit_resource(id):
    db = get_db()
    cur = db.cursor(dictionary=True)

    if request.method == 'POST':
        cur.execute(
            "UPDATE resource SET resource_name=%s,resource_type=%s WHERE resource_id=%s",
            (request.form['name'], request.form['type'], id)
        )
        db.commit()
        return redirect('/resources')

    cur.execute("SELECT * FROM resource WHERE resource_id=%s", (id,))
    resource = cur.fetchone()
    return render_template('edit_resource.html', resource=resource)

@app.route('/delete_resource/<int:id>')
def delete_resource(id):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM resource WHERE resource_id=%s", (id,))
    db.commit()
    return redirect('/resources')

# ---------------- ALLOCATION ----------------
@app.route('/allocate', methods=['GET','POST'])
def allocate():
    db = get_db()
    cur = db.cursor(dictionary=True)
    message = ""

    if request.method == 'POST':
        e = request.form['event']
        r = request.form['resource']

        # Check if resource already allocated for same event
        cur.execute("SELECT * FROM allocation WHERE event_id=%s AND resource_id=%s",(e,r))
        if cur.fetchone():
            message = "Resource already allocated!"
        else:
            cur.execute("INSERT INTO allocation(event_id,resource_id) VALUES(%s,%s)",(e,r))
            db.commit()
            message = "Allocation successful"

    # Get events & resources
    cur.execute("SELECT * FROM event")
    events = cur.fetchall()
    cur.execute("SELECT * FROM resource")
    resources = cur.fetchall()

    # Get all allocations
    cur.execute("""
        SELECT allocation.allocation_id, resource.resource_name, event.title, event.start_time, event.end_time
        FROM allocation
        JOIN event ON allocation.event_id=event.event_id
        JOIN resource ON allocation.resource_id=resource.resource_id
    """)
    allocations = cur.fetchall()

    return render_template('allocate.html', events=events, resources=resources, allocations=allocations, message=message)

# ---------------- REPORT ----------------
@app.route('/report')
def report():
    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute("""
        SELECT resource.resource_name, event.title, event.start_time, event.end_time
        FROM allocation
        JOIN event ON allocation.event_id=event.event_id
        JOIN resource ON allocation.resource_id=resource.resource_id
    """)
    report = cur.fetchall()

    return render_template('report.html', report=report)

if __name__ == "__main__":
    app.run(debug=True)
