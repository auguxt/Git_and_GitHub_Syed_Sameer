# To-Do backend API
@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():

    item_name = request.form.get("itemName", "").strip()
    item_description = request.form.get("itemDescription", "").strip()

    if not item_name or not item_description:
        return jsonify({"error": "All fields are required"}), 400

    try:
        db["todo_items"].insert_one({
            "itemName": item_name,
            "itemDescription": item_description
        })

        return redirect(url_for("success"))

    except PyMongoError:
        return jsonify({"error": "Database insertion failed"}), 500
s
