import os
import re

def parse_frontmatter(content):
    match = re.search(r'^---\s+(.*?)\s+---', content, re.DOTALL)
    if not match:
        return {}
    lines = match.group(1).split('\n')
    meta = {}
    for line in lines:
        if ':' in line:
            key, val = line.split(':', 1)
            meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta

def main():
    tasks_dir = 'tasks'
    statuses = ['Backlog', 'Todo', 'Doing', 'Done']
    categories = ['Work', 'Learning', 'Curiosity']
    
    # Collect tasks
    task_data = {cat: {status: [] for status in statuses} for cat in categories}
    
    for filename in os.listdir(tasks_dir):
        if filename.endswith('.md'):
            with open(os.path.join(tasks_dir, filename), 'r') as f:
                content = f.read()
                meta = parse_frontmatter(content)
                status = meta.get('status', 'Backlog')
                category = meta.get('category', 'Work')
                tid = meta.get('id', 'T?')
                title = meta.get('title', 'Untitled')
                
                if category not in task_data:
                    task_data[category] = {status: [] for status in statuses}
                if status not in task_data[category]:
                    task_data[category][status] = []
                
                task_data[category][status].append(f"[{tid}] {title}")

    # Generate Kanban table
    output = "# 📋 KANBAN BOARD\n\n"
    output += "| Category | " + " | ".join(statuses) + " |\n"
    output += "|:---| " + " | ".join([':---' for _ in statuses]) + " |\n"
    
    for cat in sorted(task_data.keys()):
        row = f"| **{cat}** | "
        cells = []
        for status in statuses:
            cells.append("<br>".join(task_data[cat].get(status, [])))
        output += row + " | ".join(cells) + " |\n"
    
    output += "\n\n*Generated on 2026-03-24 20:09:48*"
    
    with open('KANBAN.md', 'w') as f:
        f.write(output)

if __name__ == '__main__':
    main()
