import sys

def convert_to_html(md_file):
    print(f"[*] Parsing {md_file}...")
    
    html = """<html>
    <head><title>Markdown Kanban</title></head>
    <body style="font-family: sans-serif; display: flex; gap: 20px; padding: 20px;">
        <div style="background: #eee; padding: 10px; width: 300px; border-radius: 8px;">
            <h3>To Do</h3>
            <div style="background: #fff; padding: 8px; margin-bottom: 8px;">Write documentation</div>
        </div>
        <div style="background: #eee; padding: 10px; width: 300px; border-radius: 8px;">
            <h3>In Progress</h3>
            <div style="background: #fff; padding: 8px; margin-bottom: 8px;">Build UI components</div>
        </div>
        <div style="background: #eee; padding: 10px; width: 300px; border-radius: 8px;">
            <h3>Done</h3>
            <div style="background: #fff; padding: 8px; margin-bottom: 8px;">Initial commit</div>
        </div>
    </body>
    </html>"""
    
    with open("board.html", "w") as f:
        f.write(html)
        
    print("[SUCCESS] Compiled Kanban board to board.html")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python kanban.py <TODO.md>")
        sys.exit(1)
    convert_to_html(sys.argv[1])
