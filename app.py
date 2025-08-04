from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

DATA_FILE = 'dogs.json'

# load json file or return empty dict
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            return data
    else:
        return {}

# save updated data to json
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# home page - show all breeds
@app.route('/')
def index():
    all_dogs = load_data()
    return render_template('index.html', data=all_dogs)

# show sub-breeds for a breed
@app.route('/view/<breed>')
def view_breed(breed):
    dogs = load_data()
    if breed in dogs:
        sub_breeds = dogs[breed]
    else:
        sub_breeds = []
    return render_template('view.html', breed=breed, sub_breeds=sub_breeds)

# add a breed or sub-breed
@app.route('/add', methods=['GET', 'POST'])
def add_breed():
    if request.method == 'POST':
        breed_name = request.form['breed'].strip().lower()
        sub_breed = request.form['sub_breed'].strip().lower()

        dogs = load_data()

        if breed_name in dogs:
            if sub_breed != "" and sub_breed not in dogs[breed_name]:
                dogs[breed_name].append(sub_breed)
        else:
            if sub_breed != "":
                dogs[breed_name] = [sub_breed]
            else:
                dogs[breed_name] = []

        save_data(dogs)
        return redirect(url_for('index'))

    return render_template('add.html')

# edit sub-breeds of a breed
@app.route('/edit/<breed>', methods=['GET', 'POST'])
def edit_breed(breed):
    dogs = load_data()
    if request.method == 'POST':
        new_subs = request.form.get('sub_breeds', '')
        new_list = [s.strip().lower() for s in new_subs.split(',') if s.strip() != ""]
        dogs[breed] = new_list
        save_data(dogs)
        return redirect(url_for('view_breed', breed=breed))

    return render_template('edit.html', breed=breed, sub_breeds=dogs.get(breed, []))

# delete a breed
@app.route('/delete/<breed>')
def delete_breed(breed):
    dogs = load_data()
    if breed in dogs:
        del dogs[breed]
        save_data(dogs)
    return redirect(url_for('index'))
# main function
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)