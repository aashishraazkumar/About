import base64
import re

with open('index.html', 'r') as f:
    html = f.read()

with open('css/style.css', 'r') as f:
    css = f.read()

with open('js/script.js', 'r') as f:
    js = f.read()

with open('assets/profile.png', 'rb') as f:
    img_b64 = base64.b64encode(f.read()).decode('utf-8')
    img_data_uri = f'data:image/png;base64,{img_b64}'

html = html.replace('<link rel="stylesheet" href="css/style.css">', f'<style>\n{css}\n</style>')
html = html.replace('<script src="js/script.js"></script>', f'<script>\n{js}\n</script>')
html = html.replace('src="assets/profile.png"', f'src="{img_data_uri}"')

with open('index_single.html', 'w') as f:
    f.write(html)

print("Bundling complete.")
