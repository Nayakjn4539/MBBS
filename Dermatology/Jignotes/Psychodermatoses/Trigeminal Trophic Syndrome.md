---
status: pending
tags: []
subject: Dermatology
topic: Psychodermatoses
up: 318
---

# Trigeminal Trophic Syndrome

**Definition and Pathophysiology**
*   **Mechanism:** Develops following the interruption of the peripheral or central sensory pathways of the [[trigeminal nerve]]. 
*   **Etiology:** The actual tissue destruction is not spontaneous; the cause is self-inflicted trauma (such as picking, scratching, or rubbing) directed at the resulting anesthetic skin.

**Clinical Features**
*   **Primary Lesion:** Presents as a slowly enlarging, unilateral, uninflamed ulcer.
*   **Characteristic Location:** Typically involves the ala nasi (wing of the nose) or the adjacent cheek skin.
*   **Key Diagnostic Clue:** The **nasal tip is characteristically spared**. 
*   **Atypical Locations:** Although rare, it may occur elsewhere on the face, scalp, ear, or palate.
*   **Onset:** The appearance of the ulceration is highly variable and can develop anywhere from weeks to several years following the initial nerve injury.

> [!warning] Diagram Alert
> Face showing unilateral slowly enlarging ulceration on the ala nasi and cheek with distinct sparing of the nasal tip

**Related Condition: Cervical Trophic Syndrome**
*   A localized variant where the neck is affected.
*   Typically occurs secondary to a [[HSV Infection|herpes zoster]]-associated nerve injury. 

*Mnemonic for Trigeminal Trophic Syndrome Features:* **"TTS"**
*   **T**rauma (self-inflicted trauma due to anesthesia)
*   **T**rigeminal nerve injury
*   **S**pares the tip (nasal tip)

**Diagnosis and Evaluation**
Diagnosis relies on a high index of clinical suspicion based on the classic anatomical location, history of nerve damage, and characteristic sparing of the tip. However, because it presents as an unhealing ulcer, a biopsy is usually indicated.

| Conditions to Exclude via Biopsy |
| :--- |
| Cutaneous tumor (e.g., to rule out basal cell or squamous cell carcinomas) |
| Granulomatous etiologies |
| Infectious etiologies |

**Management**
The therapeutic approach focuses on stopping the cycle of mechanical damage to the denervated area.
*   **Barrier Protection:** The most appropriate treatment is preventing ongoing injury to the anesthetic skin by physical occlusion (e.g., using protective dressings).
*   **Medical Therapy:** The addition of psychotropic medications may be necessary to manage the patient's compulsion to pick or traumatize the site.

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
