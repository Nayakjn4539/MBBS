---
status: pending
tags: []
subject: Physiology
topic: Hypoxia And Oxygen Therapy
up: 577
---
# Stagnant Hypoxia

**Definition:**
Stagnant hypoxia (also commonly referred to as ischemic hypoxia or circulatory hypoxia) is a condition where the blood flow to a tissue is so low that adequate oxygen cannot be delivered to the cells. Crucially, in this type of hypoxia, the arterial PO2 and the hemoglobin concentration are completely normal. The defect lies entirely in the delivery mechanism (the circulation).

#### Pathophysiology
*   **Normal Oxygen Loading:** The pulmonary ventilation and gas exchange in the lungs are normal. The [[hemoglobin]] within the red blood cells is fully saturated with oxygen.
*   **Impaired Delivery:** The [[cardiac output]] is diminished, or local vascular resistance is too high, leading to sluggish tissue perfusion.
*   **Increased Extraction:** Because the blood moves so slowly through the capillaries, the tissues are forced to extract a much higher percentage of oxygen from the available blood.
*   **Venous Blood Changes:** This heightened extraction results in a drastically reduced venous PO2 and an increased accumulation of carbon dioxide and metabolic waste products in the tissues.
*   **Clinical Presentation:** Patients often present with cold extremities and **peripheral cyanosis** due to the high concentration of deoxygenated hemoglobin in the sluggish capillary beds.

> [!warning] Diagram Alert
> Flowchart showing normal alveolar oxygen loading into the pulmonary capillaries, followed by impaired forward flow via a failing heart or obstructed vessel, ultimately leading to oxygen starvation at the cellular level

#### Causes of Stagnant Hypoxia

Causes can be broadly divided into conditions that affect the entire systemic circulation and conditions that affect only a specific local vascular bed.

| Category | Specific Condition | Pathophysiological Mechanism |
| :--- | :--- | :--- |
| **Generalized (Systemic)** | [[Heart failure]] | The heart fails to act as an effective pump, severely reducing the overall cardiac output and slowing systemic blood flow. |
| | Circulatory shock | A profound drop in [[blood pressure]] and widespread circulatory failure (e.g., [[cardiogenic shock]], [[hypovolemic shock]] from severe hemorrhage). |
| **Localized (Regional)** | [[Thrombosis]] | Formation of a stationary blood clot within a vessel, physically obstructing local tissue perfusion. |
| | [[Embolism]] | A traveling clot or foreign material that lodges in a smaller vessel, blocking distal blood flow. |

**Mnemonic**
To remember the common causes of stagnant hypoxia, think of a patient clutching their **CHEST**:
*   **C** - Cardiac failure
*   **H** - Hemorrhage (leading to hypovolemia/shock)
*   **E** - Embolism
*   **S** - [[Shock]] (circulatory failure)
*   **T** - Thrombosis

#### Role of [[Oxygen Therapy]] in Stagnant Hypoxia
*   **Clinical Efficacy:** Oxygen therapy is of limited use (generally considered less than 50% useful) for managing stagnant hypoxia. 
*   **Physiological Rationale:** Because the [[pulmonary circulation]] is intact, the arterial blood is already nearly 100% saturated with oxygen. Administering 100% oxygen will only marginally increase the amount of dissolved oxygen in the plasma. It does not correct the fundamental problem: sluggish blood flow.
*   **Treatment Focus:** Definitive management must address the underlying circulatory defect, which involves restoring normal cardiac output, expanding fluid volume, or clearing vascular obstructions (e.g., using thrombolytics for a thrombosis).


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
