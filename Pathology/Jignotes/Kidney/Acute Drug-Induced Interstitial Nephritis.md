---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 704
---

# Acute Drug-Induced Interstitial Nephritis

### Definition and Overview
Acute drug-induced interstitial nephritis (also recognized as allergic interstitial nephritis) is a form of [[acute renal failure]] classified specifically as intrarenal azotemia. It is characterized by the inflammatory involvement of the renal tubules and the surrounding renal interstitium. 

### Etiology
The condition is classically triggered by an adverse hypersensitivity reaction to certain medications. The most commonly implicated drug classes include:
*   **NSAIDs** (Non-steroidal anti-inflammatory drugs)
*   **[[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin]]**
*   **Diuretics**

> **Mnemonic:** 
> To remember the common culprit drugs, think of the acronym **PND**:
> **P** = **Penicillin**
> **N** = **NSAIDs**
> **D** = **Diuretics**

### Clinical Presentation
The onset of symptoms does not occur immediately; patients typically present **days to weeks** after starting the offending medication. The clinical manifestation is classically characterized by a specific triad of findings:
1.  **Oliguria**: A significant decrease in urine output due to acute impairment of renal function.
2.  **[[Fever]]**: A systemic sign of the underlying inflammatory/allergic process.
3.  **Skin rash**: A cutaneous manifestation of the hypersensitivity reaction.

> **Mnemonic:**
> To remember the classic presentation, remember that patients present **FOR** treatment:
> **F** = **Fever**
> **O** = **Oliguria**
> **R** = **Skin rash**

### Laboratory Findings
The diagnostic hallmark of allergic interstitial nephritis can be found during routine urine analysis. 
*   **[[urine examination#Urine Microscopy|Urine microscopy]]**: The presence of **[[Neutrophil Structure and Function|eosinophils]]** in the urinary sediment is a highly characteristic and heavily tested laboratory finding.

### Clinical & Laboratory Summary Table

| Feature Category | Specific Findings |
| :--- | :--- |
| **Onset Timeline** | Days to weeks after initiating the drug |
| **Clinical Symptoms** | Oliguria, Fever, Skin rash |
| **Urine Findings** | Eosinophils present in the urinary sediment |
| **Renal Function** | Signs of acute renal failure / intrarenal azotemia |

> [!warning] Diagram Alert
> flowchart depicting the timeline and pathogenesis of acute drug-induced interstitial nephritis, starting from drug exposure (NSAIDs, Penicillin, Diuretics), leading to the classic clinical triad (fever, rash, oliguria) and eosinophiluria, culminating in either resolution upon drug cessation or progression to renal papillary necrosis

### Complications
If the condition is not recognized promptly and the offending agent is continued, the severe ongoing inflammation can progress to **[[NSAID-Associated Nephropathy#Renal Papillary Necrosis|renal papillary necrosis]]** (necrosis of the renal papillae). 

### Management and Prognosis
*   **Primary Intervention**: The cornerstone of treatment is the immediate **cessation of the offending drug**.
*   **Prognosis**: The condition typically resolves completely once the causative medication is withdrawn, provided that irreversible damage (like renal papillary necrosis) has not already occurred.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
