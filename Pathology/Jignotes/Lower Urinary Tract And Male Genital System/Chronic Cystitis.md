---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 738
---

# Chronic Cystitis

### Pathogenesis and Etiology
Chronic cystitis arises as a direct consequence of repeated and recurrent attacks of [[acute cystitis]] (persistent [[Treatment of Urinary Tract Infections|urinary tract infections]]). The continuous state of inflammation drives progressive architectural and structural alterations within the tissues of the [[urinary bladder]]. 

### Clinical Features
Patients generally present with chronic lower urinary tract symptoms, though systemic manifestations of bacteremia (such as fever and chills) are usually absent unless there is an acute exacerbation. Common clinical presentations include:
*   Dysuria (pain or discomfort during urination)
*   Urinary frequency and urgency
*   Suprapubic pain or lower abdominal discomfort

### Morphological Features

> [!warning] Diagram Alert
> Gross and microscopic illustration of chronic cystitis showing a thickened, contracted bladder wall with a granular mucosal surface, alongside a histological view highlighting mucosal ulceration, granulation tissue, and dense chronic inflammatory cell infiltrates in the muscularis.

#### Gross (Macroscopic) Pathology
*   **Mucosal Surface:** The mucosal epithelium appears distinctly thickened, red, and granular.
*   **Lesions:** There is a frequent formation of projecting polypoid masses extending into the lumen.
*   **Bladder Architecture:** In long-standing cases, continuous cycles of tissue injury and healing lead to a markedly thickened bladder wall and an overall shrunken bladder cavity (contracted bladder).

#### Microscopic (Histological) Pathology
*   **Epithelium:** Shows patchy ulceration of the bladder mucosa.
*   **Lamina Propria:** Formation of highly vascular granulation tissue, especially prominent in the regions forming the polypoid masses.
*   **Deeper Tissue Layers:** The submucosa and the muscular coat (detrusor muscle) exhibit significant [[fibrosis]] and dense infiltration by chronic inflammatory cells (predominantly [[lymphocytes]], [[macrophages]], and plasma cells).

### Morphological Summary Table

| Feature Category | Key Pathological Findings |
| :--- | :--- |
| **Gross Appearance** | Thickened, red, granular mucosa; presence of polypoid masses; thickened bladder wall; shrunken bladder cavity. |
| **Microscopic Appearance** | Patchy mucosal ulceration; prominent granulation tissue; fibrosis involving the submucosa and muscular coat; dense infiltrates of chronic inflammatory cells. |

### Special Morphological Variants
*   **Follicular Cystitis:** A specific histological variant of chronic cystitis characterized by the extensive formation of lymphoid follicles within the bladder mucosa.
*   **Cystitis Cystica:** A chronic reactive condition characterized by the downward growth of urothelium into the underlying connective tissue forming cystic spaces, which can occasionally be a precursor setting for [[adenocarcinoma]] of the bladder.
*   **Hunner's Cystitis:** A specific form of chronic bladder inflammation often associated with classic interstitial cystitis, presenting with characteristic focal lesions.

### Mnemonic
To easily recall the cardinal pathological features of Chronic Cystitis, remember the acronym **CRISP**:
*   **C** – Chronic inflammatory cells
*   **R** – Red, granular, and thickened mucosal epithelium
*   **I** – Infiltration and fibrosis of the muscular coat
*   **S** – Shrunken bladder cavity
*   **P** – Polypoid masses and Patchy ulceration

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
