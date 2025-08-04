from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Simple in-memory storage for form data
forms_data = []


@app.route('/')
def index():
    """Main page with form to add new entries"""
    return render_template('index.html')


@app.route('/add', methods=['POST'])
def add_form():
    """Add a new form entry"""
    name = request.form['name']
    email = request.form['email']
    age = request.form['age']
    address = request.form['address']
    phone = request.form['phone']

    # Create a new form entry
    new_form = {
        'id': len(forms_data) + 1,
        'name': name,
        'email': email,
        'age': int(age),
        'address': address,
        'phone': phone
    }

    # Add to our storage
    forms_data.append(new_form)

    # Redirect back to main page
    return redirect(url_for('index'))


@app.route('/view')
def view_entries():
    """View all form entries with search and filter"""
    # Get search and filter parameters
    search_query = request.args.get('search', '').strip()
    min_age = request.args.get('min_age', '')
    max_age = request.args.get('max_age', '')

    # Start with all forms
    filtered_forms = forms_data.copy()

    # Apply search filter
    if search_query:
        filtered_forms = [
            form for form in filtered_forms
            if search_query.lower() in form['name'].lower() or
               search_query.lower() in form['email'].lower()
        ]

    # Apply age filter
    if min_age:
        try:
            min_age_int = int(min_age)
            filtered_forms = [form for form in filtered_forms if form['age'] >= min_age_int]
        except ValueError:
            pass

    if max_age:
        try:
            max_age_int = int(max_age)
            filtered_forms = [form for form in filtered_forms if form['age'] <= max_age_int]
        except ValueError:
            pass

    return render_template('view.html', forms=filtered_forms,
                           search_query=search_query, min_age=min_age, max_age=max_age)


@app.route('/delete')
def delete_page():
    """Show delete page with all entries and search/filter"""
    # Get search and filter parameters
    search_query = request.args.get('search', '').strip()
    min_age = request.args.get('min_age', '')
    max_age = request.args.get('max_age', '')

    # Start with all forms
    filtered_forms = forms_data.copy()

    # Apply search filter
    if search_query:
        filtered_forms = [
            form for form in filtered_forms
            if search_query.lower() in form['name'].lower() or
               search_query.lower() in form['email'].lower()
        ]

    # Apply age filter
    if min_age:
        try:
            min_age_int = int(min_age)
            filtered_forms = [form for form in filtered_forms if form['age'] >= min_age_int]
        except ValueError:
            pass

    if max_age:
        try:
            max_age_int = int(max_age)
            filtered_forms = [form for form in filtered_forms if form['age'] <= max_age_int]
        except ValueError:
            pass

    return render_template('delete.html', forms=filtered_forms,
                           search_query=search_query, min_age=min_age, max_age=max_age)


@app.route('/delete/<int:form_id>')
def delete_form(form_id):
    """Delete a form entry by ID"""
    global forms_data
    forms_data = [form for form in forms_data if form['id'] != form_id]
    return redirect(url_for('delete_page'))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)