### Create `venv`

```bash
python3 -m venv venv
```

### Activate `venv`

On **macOS / Linux**:

```bash
source venv/bin/activate
```

On **Windows (Command Prompt)**:

```cmd
venv\Scripts\activate
```

Once activated, `(venv)` appears in your terminal prompt. To exit later, run `deactivate`.

## 2. Install Dependencies

With `venv` active, install the required packages:

```bash
pip install -r requirements.txt
```

## 3. Configure `.env`

Create a `.env` file in the project root with your `MONGO_URI` pointing to the `sample_to_delete` database:

```env
MONGO_URI=mongodb+srv://userName:your_password@cluster0.oqrvch0.mongodb.net/sample_to_delete?retryWrites=true&w=majority
```

- Keep `.env` listed in `.gitignore` so credentials are not pushed to GitHub.

## 4. Run the Flask Application

Start the server inside your active `venv`:

```bash
python3 app.py
```

The app runs at `http://127.0.0.1:5000`.
