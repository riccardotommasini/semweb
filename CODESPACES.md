# Running the practice in GitHub Codespaces

No local installation needed: Codespaces gives you a browser-based VS Code with
Python, RDFLib and Jupyter already set up. A free GitHub account is enough
(personal accounts include a monthly free quota of Codespaces hours).

## 1. Open the Codespace

1. Open the course repository on GitHub.
2. Click **Code** → **Codespaces** tab → **Create codespace on main**.
3. Wait 1–2 minutes the first time. The dependencies from `requirements.txt` are
   installed automatically (the terminal shows `pip install` while it runs).

## 2. Open a notebook

1. In the file explorer (left), open `notebooks/` and click the notebook for your
   edition, e.g. `Practice_EN.ipynb` or `Practice_FR.ipynb`.
2. If asked to install extensions, accept (Python and Jupyter).
3. Top right, click **Select Kernel** → **Python Environments** → the
   `/usr/local/bin/python` entry (Python 3.12).

## 3. Run

- Run the first cell and continue **from the top, in order**: later cells depend on
  earlier ones.
- `Shift+Enter` runs the current cell and moves to the next one.
- If something behaves oddly, use **Restart** in the notebook toolbar and run again
  from the top.

## 4. Save and stop

- Edits are saved in the Codespace (`Ctrl/Cmd+S`). They are **not** pushed to the
  course repository.
- To keep your work, download the notebook (right-click → **Download**) before you
  delete the Codespace.
- Stop a Codespace you are not using: **Codespaces** menu (bottom-left corner) →
  **Stop Current Codespace**. It stops automatically after 30 minutes of
  inactivity. Reopen it later from <https://github.com/codespaces>.

## Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: rdflib` | Run `pip install -r requirements.txt` in the terminal, then restart the kernel. |
| No kernel listed | Reload the window (`F1` → *Developer: Reload Window*), then select the kernel again. |
| DBpedia or Wikidata queries fail | These are public online services; they can be slow or down. Retry later. |

---

# Exécuter le TD dans GitHub Codespaces

Aucune installation locale : Codespaces fournit un VS Code dans le navigateur avec
Python, RDFLib et Jupyter déjà prêts. Un compte GitHub gratuit suffit.

1. Sur GitHub, ouvrez le dépôt du cours → **Code** → onglet **Codespaces** →
   **Create codespace on main**. Patientez 1–2 minutes (installation automatique).
2. Ouvrez `notebooks/Practice_FR.ipynb` (ou l'édition voulue).
3. **Select Kernel** → **Python Environments** → Python 3.12 (`/usr/local/bin/python`).
4. Exécutez les cellules **dans l'ordre, depuis le début** (`Maj+Entrée`). En cas de
   comportement étrange : **Restart**, puis relancez depuis le début.
5. Vos modifications restent dans le Codespace et ne sont pas poussées vers le
   dépôt du cours : téléchargez votre notebook (clic droit → **Download**) avant de
   supprimer le Codespace. Arrêtez-le via le menu **Codespaces** (en bas à gauche) →
   **Stop Current Codespace** ; il s'arrête seul après 30 minutes d'inactivité.
