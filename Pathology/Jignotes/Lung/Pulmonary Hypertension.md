---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 533
---

# Pulmonary Hypertension

### Basic Principles & Definition
Pulmonary hypertension is a vascular condition characterized by abnormally high pressure within the pulmonary circuit. 
*   **Diagnostic Criterion:** It is defined hemodynamically by a mean arterial pressure greater than 25 mm Hg. 
*   *(Note: The normal mean arterial pressure in the pulmonary circuit is typically around 10 mm Hg)*.

### Morphologic Features
The pathologic changes in the pulmonary vasculature are distinct and correlate with the severity of the elevated pressure. Key histologic and gross features include:
*   **[[Atherosclerosis]]:** Involvement of the pulmonary trunk.
*   **Smooth muscle hypertrophy:** Notably affecting the pulmonary arteries.
*   **Intimal fibrosis:** Thickening of the innermost layer of the vessels.
*   **Plexiform lesions:** These are characteristic, complex tufts of capillary formations that emerge in severe, long-standing disease. 

> **Mnemonic:** Remember the vascular changes in Pulmonary Hypertension with **A SIP**:
> **A**therosclerosis (pulmonary trunk)
> **S**mooth muscle hypertrophy
> **I**ntimal fibrosis
> **P**lexiform lesions

> [!warning] Diagram Alert
> microscopic structure of a normal pulmonary artery compared to a pulmonary artery with smooth muscle hypertrophy, intimal fibrosis, and plexiform lesions

### Clinical Presentation & Consequences
Patients with pulmonary hypertension primarily present with signs of compromised pulmonary blood flow and right ventricular strain. 

| Clinical Feature | Pathophysiologic Basis |
| :--- | :--- |
| **Exertional dyspnea** | Inability to adequately increase pulmonary blood flow during exercise to meet oxygen demands. |
| **Dry cough** | Secondary to chronic respiratory tract irritation and underlying pulmonary disorders. |
| **Chest pain** | Caused by the dilatation of the root of the pulmonary artery. |
| **Exercise-induced peripheral cyanosis** | Severe mismatch in oxygen supply and demand during physical activity. |

**Progression to Cor Pulmonale**
Chronically elevated pulmonary pressures lead to an increased afterload on the right heart. This results in right ventricular hypertrophy and eventually progresses to cor pulmonale (dilatation and/or hypertrophy of the right ventricle due to a primary respiratory or pulmonary vascular disorder). 

If [[right-sided heart failure]] ensues, patients manifest with overt systemic venous congestion. Signs include:
1.  **Peripheral edema**
2.  **Raised jugular venous pressure**
3.  **Tender [[Chronic Liver Disease|hepatomegaly]]**
4.  **Cardiac enlargement** with a right ventricular third heart sound and a gallop rhythm

> [!warning] Diagram Alert
> flowchart showing the progression of elevated pulmonary arterial pressure leading to right ventricular hypertrophy and culminating in cor pulmonale and right-sided heart failure

### Subclassification
Based on its underlying etiology, pulmonary hypertension is broadly subclassified into:
*   **Primary pulmonary hypertension** (idiopathic).
*   **Secondary pulmonary hypertension** (due to known underlying causes such as chronic lung disease, recurrent thromboemboli, or left-sided heart failure).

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
