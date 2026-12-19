# To create tabular coloumn of backlinks in Empty notes.
Copy the below block of code and paste in empty node notes to see all linked notes. 
No need to open side panel to see the linked notes
```text
```dataview 
TABLE WITHOUT ID
  file.folder as "Location/Subject",
  file.link as "File",
  status as "Status",
  choice(
    contains(lower(string(status)), "done") 
    OR contains(lower(string(status)), "read"), 
    "✅ " + dateformat(file.mtime, "yyyy-MM-dd"), 
    "⏳ Pending"
  ) as "Completion Date"
FROM [[BACK LINK WORD]]
SORT file.name ASC```
```

# To create folder structure tables that update with time
This code block is to be pasted in the notes that we plan to substitute for the canvas files as canvas files dont autoupdate by scanning the YAML tag for note status.
Save this file in the parent folder next to "Jignotes" for best use case.
````text
```dataviewjs
const btn = dv.el("button", "🔄 Render Project Directory");
const container = dv.el("div", "");

btn.onclick = () => {
    container.innerHTML = ""; // Clear old data
    // 1. SETUP PATH
	// Change this to your exact folder path!
    let sourceFolder = "Anatomy/Jignotes";
    // 2. GET NOTES
    let pages = dv.pages(`"${sourceFolder}"`);
    // 3. GROUP BY FOLDER
    let groups = pages.groupBy(p => p.file.folder);
    // 4. SORT THE FOLDERS (GROUPS)
	// Logic: Find the smallest "up" number in each folder and use that to order the folders
    let sortedGroups = groups.sort(group => {
        let upValues = group.rows.map(n => Number(n.up)).filter(n => !isNaN(n));
        // If a folder has numbers, use the smallest one. If not, push it to the end (999999).
        return upValues.length > 0 ? Math.min(...upValues) : 999999;
    }, 'asc');

    let finalHtml = "";
    // 5. LOOP AND GENERATE HTML
    for (let group of sortedGroups) {
        let folderName = group.key.split("/").pop();
        // Start the HTML Block
        let htmlBlock = `<details style="border: 1px solid var(--background-modifier-border); padding: 10px; border-radius: 5px; margin-bottom: 10px;">
        <summary style="cursor: pointer; font-weight: bold;">📂 ${folderName} (${group.rows.length})</summary>
        <table style="width: 100%; margin-top: 10px;">
            <thead>
                <tr>
                    <th style="width: 10%; text-align: left;">No.</th>
                    <th style="text-align: left;">Note</th>
                    <th style="text-align: left;">Status</th>
                    <th style="text-align: left;">Date</th>
                </tr>
            </thead>
            <tbody>`;
	    // 6. SORT THE NOTES (ROWS)
	    // Logic: Sort strictly by the 'up' number
        let sortedRows = group.rows.sort(k => Number(k.up) || 999999, 'asc');
        // Status Logic
        for (let page of sortedRows) {
            let statusText = page.status ? String(page.status) : "";
            let isDone = statusText.toLowerCase().includes("done") || statusText.toLowerCase().includes("read");
            let displayDate = isDone ? page.file.mtime.toFormat("yyyy-MM-dd") : "";
            let displayIcon = isDone ? "✅" : "⏳";
            // Serial Number Logic (Show '-' if 'up' is missing)
            let serialNum = page.up !== undefined ? page.up : "-"; 
			
            htmlBlock += `<tr>
                <td><b>${serialNum}</b></td>
                <td><a href="${page.file.path}" class="internal-link">${page.file.name}</a></td>
                <td>${statusText}</td>
                <td>${displayIcon} ${displayDate}</td>
            </tr>`;
        }
        htmlBlock += `</tbody></table></details>`;
        finalHtml += htmlBlock;
    }
    
    container.innerHTML = finalHtml;
};
```
````

# Template to add at the top of new notes(YAML data)
```text
---
status: pending
tags: []
subject: [Subject Folder Name ]
topic: COMMUNICABLE DISEASES
up:
---
```

# Template to hunt down ghostlinks.
````
```dataviewjs
const unresolved = dv.app.metadataCache.unresolvedLinks;

// 1. Create a dictionary to group source paths by ghost link
const ghostMap = {};

for (let sourcePath in unresolved) {
    // FILTER: Ignore .canvas files
    if (sourcePath.endsWith(".canvas")) continue;

    // FILTER: Ignore files without YAML frontmatter
    const file = app.vault.getAbstractFileByPath(sourcePath);
    if (!file) continue;
    
    const cache = app.metadataCache.getFileCache(file);
    if (!cache || !cache.frontmatter) continue;

    let links = unresolved[sourcePath];
    if (Object.keys(links).length > 0) {
        for (let link in links) {
            let count = links[link];
            if (!ghostMap[link]) {
                ghostMap[link] = [];
            }
            // Store as object with path and frequency count
            ghostMap[link].push({ path: sourcePath, count: count });
        }
    }
}

// 2. Format the output: GhostLink :: Path1|Count1 :: Path2|Count2
let fileContent = "";

for (let ghostLink in ghostMap) {
    let entries = ghostMap[ghostLink].map(e => `${e.path}|${e.count}`).join("::");
    fileContent += `${ghostLink}::${entries}\n`;
}

// Define the output filename
const fileName = "ghost_links_export.txt";

// 3. Write the file to the root of your vault
try {
    await app.vault.adapter.write(fileName, fileContent);
    dv.paragraph(`✅ **Success:** Updated \`${fileName}\` with frequency counts.`);
    dv.paragraph(`*Total unique ghost links found: ${Object.keys(ghostMap).length}*`);
} catch (error) {
    dv.paragraph(`❌ **Error writing file:** ${error}`);
}
```
````

# To make 20th NOTEBOOK from tags use this
````
```query
path:"ENT/Jignotes/" (tag:#marrow OR tag:#pg)
```
````