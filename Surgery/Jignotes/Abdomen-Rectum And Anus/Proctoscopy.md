---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Rectum And Anus
up: 390
---

# Proctoscopy

### Definition
**Proctoscopy** is the visual examination of the anal canal and the lower part of the rectum using a specialized instrument called a proctoscope. It is usually performed after a digital rectal examination (DRE) to inspect the mucosa and detect pathologies that may not be palpable.

---

### Indications

| Category | Specific Indications |
| :--- | :--- |
| **Diagnostic** | • **[[Haemorrhoids]] (Piles):** To assess number, size, degree, and position.<br>• **[[Anal Fissure]]:** To visualize chronic fissures (contraindicated in acute painful fissures).<br>• **[[Fistula-in-ano]]:** To identify the internal opening of the fistula.<br>• **Rectal bleeding:** To identify the source (e.g., piles, proctitis, malignancy).<br>• **[[Rectal Prolapse]]:** To differentiate mucosal vs. complete prolapse.<br>• **Growth/Tumor:** To visualize ulcers, polyps, or carcinoma in the anal canal. |
| **Therapeutic** | • **Injection Sclerotherapy:** For early-degree haemorrhoids.<br>• **Rubber Band Ligation:** For internal haemorrhoids.<br>• **Removal of Foreign Bodies**. |

---

### Contraindications
*   **Acute Anal Fissure:** Due to severe pain and sphincter spasm, proctoscopy is contraindicated. It may be deferred until the pain subsides or performed under anaesthesia.
*   **Anal Stenosis:** Narrowing of the anal canal may prevent insertion.

---

### Patient Positioning
Various positions can be used depending on the patient's condition and the procedure required:

1.  **Left Lateral Position (Sim’s Position):** The most common position. The patient lies on the left side with hips flexed and knees drawn up. Useful for routine examination.
2.  **Knee-Elbow Position:** The patient kneels with buttocks elevated and head down resting on elbows. Provides good visualization but may be embarrassing for the patient.
3.  **Lithotomy Position:** Patient lies supine with legs elevated in stirrups. Best for bimanual examination and surgical interventions.
4.  **Dorsal Position:** Patient supine with hips flexed; often used if the patient is too ill to move.

---

### Technique of Proctoscopy

> [!warning] Diagram Alert
> Drawing showing the two-stage insertion of a proctoscope. Stage 1: Insertion upwards and forwards towards the umbilicus (axis of anal canal). Stage 2: Tilting the instrument downwards and backwards towards the sacrum (axis of rectum).

1.  **Preparation:** Explain the procedure to the patient. Ensure the bladder is empty.
2.  **Inspection & DRE:** Always perform inspection of the [[perineum]] and a Digital Rectal Examination first to rule out obstruction or severe tenderness.
3.  **Lubrication:** Thoroughly lubricate the proctoscope and the obturator with jelly.
4.  **Insertion (The Two-Step Manoeuvre):**
    *   **Step 1:** Introduce the instrument gently through the anal verge in the direction of the **Umbilicus** (upwards and forwards). This follows the axis of the anal canal.
    *   **Step 2:** Once the anal canal is passed, depress the handle and direct the instrument posteriorly towards the **Sacrum**. This follows the axis of the rectum.
5.  **Visualization:** Remove the obturator. Attach a light source to visualize the interior.
6.  **Withdrawal:** Slowly withdraw the proctoscope. This is the **most important phase**. Inspect the walls of the rectum and anal canal as the lumen closes behind the instrument.
    *   *Note:* Internal piles will prolapse into the lumen of the proctoscope during withdrawal.

**Mnemonic for Insertion Direction:**
**"U before S"**
**U**mbilicus first (Anal canal axis), then **S**acrum (Rectal axis).

---

### Observations During Proctoscopy

During the examination, the clinician must systematically look for:

*   **Haemorrhoids (Internal):**
    *   Typically located at **3, 7, and 11 o'clock** positions (left lateral, right posterior, and right anterior).
    *   Note the size, degree, and surface appearance (e.g., strawberry appearance of inflammation).
*   **Internal Opening of Fistula-in-ano:** Often seen as a small depression or a bead of pus.
*   **Mucosa:** Check for inflammation ([[proctitis]]), ulceration (e.g., solitary rectal ulcer, Crohn's), or pallor.
*   **Growths:** Rectal polyp or carcinoma (though finger palpation is often more sensitive for detection, visualization confirms appearance).
*   **Discharge:** Presence of blood, mucus, or pus.

---

### Complications
*   **Perforation:** Rare, but possible if excessive force is used or the bowel is diseased (e.g., severe colitis).
*   **Bleeding:** Usually minor, from traumatizing haemorrhoids.
*   **Pain:** If performed roughly or in the presence of a fissure.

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
