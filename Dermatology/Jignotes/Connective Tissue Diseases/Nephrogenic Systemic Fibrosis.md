---
status: pending
tags: []
subject: Dermatology
topic: Connective Tissue Diseases
up: 155
---

# Nephrogenic Systemic Fibrosis

Nephrogenic systemic fibrosis (NSF) is a fibrosing skin condition that closely resembles scleromyxedema both clinically and histologically, but occurs in a distinct clinical setting. 

### Etiology and Pathogenesis
* **Primary Risk Factor:** It characteristically develops in patients with renal insufficiency undergoing hemodialysis, though it can also occur in patients with [[acute renal failure]] who have never had dialysis.
* **Triggering Agent:** Epidemiologic and x-ray emission spectroscopic studies have strongly implicated exposure to gadolinium-containing MRI contrast agents. The incidence of NSF has decreased significantly since the use of these contrast agents was limited in patients with renal failure.
* **Co-factors:** Several co-existing states may play important roles in the pathogenesis, including:
  * Concurrent [[Hospital Infection Control|infection]]
  * Increased serum [[phosphate]] concentrations
  * Increased serum [[calcium]] concentrations
  * [[Acidosis]]

### Clinical Features
* **Cutaneous Findings:** Patients develop thickened sclerotic or edematous papules and plaques that primarily involve the extremities and the trunk.
* **Ocular Findings:** Yellow scleral plaques and scleral telangiectasia that can mimic the appearance of [[conjunctivitis]].
* **Subcutaneous Findings:** Soft tissue calcification is rare, but when it does occur, it can be extremely extensive.

> [!warning] Diagram Alert
> clinical presentation of thickened sclerotic plaques of nephrogenic systemic fibrosis on the extremities and trunk

### Systemic Involvement
While systemic involvement is generally absent, when it occurs, it is characterized by [[fibrosis]] and calcification of internal structures, including:
* Diaphragm
* Psoas muscle
* Renal tubules
* Rete testes

### Histopathology
The histological findings are essentially identical to those of scleromyxedema. 
* In its earliest form, the biopsy shows mucin accumulation along with collagen deposition.
* There is a characteristic proliferation of CD34+ cells in the dermis.

### Differential Diagnosis
Clinically and histologically, NSF must be carefully distinguished from scleromyxedema. 

| Feature | Nephrogenic systemic fibrosis | Scleromyxedema |
| :--- | :--- | :--- |
| **Facial Involvement** | Generally absent | Typically present (can cause a leonine facies) |
| **Histology** | Proliferation of CD34+ cells, lacks plasma cells | Characterized by the presence of plasma cells |
| **Laboratory** | Absence of paraproteinemia | Presence of paraproteinemia |
| **Underlying Condition** | Renal insufficiency / renal failure | Usually associated with a plasma cell dyscrasia |

> **Mnemonic for NSF Features:**
> **N**ephropathy (requires renal insufficiency or acute renal failure)
> **S**clerotic plaques (sparing the face)
> **F**ibroblasts / fibrosis triggered by **Gadolinium**

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
