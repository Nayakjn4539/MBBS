---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 516
---

# Acute Respiratory Distress Syndrome

### Acute Respiratory Distress Syndrome (ARDS)

**Definition and Terminology**
Acute Respiratory Distress Syndrome is a severe, life-threatening clinical syndrome that represents the extreme end of the spectrum of acute lung injury (ALI). 
*   It is defined pathologically by the presence of diffuse alveolar damage (DAD).
*   It is frequently referred to by alternative terms, most notably shock lung or adult respiratory distress syndrome.
*   It manifests clinically as a severe form of noncardiogenic pulmonary edema.

**Etiology and Risk Factors**
ARDS is not a specific disease itself, but rather a catastrophic pulmonary complication triggered by a wide variety of severe systemic or pulmonary insults.
*   **[[Shock]]**: It is a classic complication of severe shock states, particularly [[septic shock]] and [[hypovolemic shock]] complicated by trauma.
*   **Severe Infections**: Systemic infections, including severe [[malaria]] and [[Rocky Mountain spotted fever]], can directly precipitate the syndrome.
*   *Please note: Additional common triggers not explicitly listed in the provided sources include [[pneumonia]], gastric aspiration, and [[acute pancreatitis]]. You may want to independently verify this supplemental information.*

**Mnemonic for Complications of Shock**
ARDS is one of the most critical complications of cardiovascular collapse. The major complications of shock can be easily remembered using the acronym **ADAM**:
*   **A** — Acute Respiratory Distress Syndrome (ARDS)
*   **D** — Disseminated Intravascular Coagulation (DIC)
*   **A** — [[Acute Renal Failure]] (ARF)
*   **M** — Multiple Organ Dysfunction Syndrome (MODS)

**Pathogenesis**
The core underlying defect in ARDS is widespread, profound injury to the lung's filtering mechanism.
1. **Initial Insult:** An inciting event, such as bacterial sepsis or trauma, triggers a massive systemic or local inflammatory response.
2. **Capillary Damage:** This inflammatory cascade leads to severe diffuse alveolar capillary damage.
3. **Fluid Leakage:** The damage destroys the integrity of the alveolar-capillary barrier, leading to massively increased permeability. Protein-rich fluid rapidly leaks into the alveolar spaces, creating noncardiogenic pulmonary edema. 

> [!warning] Diagram Alert
> flowchart illustrating the pathogenesis of ards from initial endothelial injury to increased capillary permeability and noncardiogenic pulmonary edema

**Morphology: Diffuse Alveolar Damage (DAD)**
The hallmark histopathological lesion of ARDS is diffuse alveolar damage. 

*The following morphological progression is standard pathological knowledge provided to enhance your understanding of DAD, though it extends beyond the provided sources and should be independently verified:*
*   **Exudative Phase (0-7 days):** Marked by profound [[Hemodynamic Pulmonary Edema|pulmonary edema]], capillary congestion, and the deposition of fibrin-rich hyaline membranes lining the alveolar walls.
*   **Proliferative/Organizing Phase (1-3 weeks):** Characterized by Type II pneumocyte hyperplasia (as the lung attempts to regenerate the alveolar lining), interstitial inflammation, and early fibroblastic proliferation.
*   **Fibrotic Phase (weeks to months):** In some survivors, healing results in dense interstitial fibrosis and permanent structural remodeling of the lung parenchyma.

**Clinical Features**
Patients with ARDS typically present with an acute, fulminant clinical course. Key features include:
*   **Rapid Onset:** Symptoms develop acutely following the precipitating event (e.g., severe infection, massive trauma).
*   **Respiratory Insufficiency:** Life-threatening inability to adequately oxygenate blood or ventilate the lungs.
*   **Cyanosis:** Bluish discoloration of the skin and mucous membranes due to profound, refractory hypoxemia.

**Comparison of Pulmonary Edema Types**

| Feature | Cardiogenic Pulmonary Edema | [[Respiratory distress syndrome\|ARDS]] (Noncardiogenic Pulmonary Edema) |
| :--- | :--- | :--- |
| **Primary Mechanism** | Increased hydrostatic pressure | Increased capillary permeability |
| **Alveolar Barrier** | Intact | Severe diffuse alveolar capillary damage |
| **Edema Fluid** | Transudate (Protein-poor) | Exudate (Protein-rich) |

*(Note: The specific distinctions regarding protein content and hydrostatic pressure in this table are derived from general medical knowledge to provide a comprehensive comparison and are not explicitly detailed in the provided sources).*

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
