---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Nerves
up: 610
---

# Obturator Nerve

### Root Value and Origin
The obturator nerve is the principal nerve of the medial (adductor) compartment of the thigh. It arises from the **ventral divisions** of the ventral primary rami of the **L2, L3, and L4** segments of the spinal cord. *(Note: The femoral nerve arises from the dorsal divisions of the same spinal segments).*

### Course and Relations
**In the Abdomen:**
*   The nerve emerges on the medial border of the [[psoas major]] muscle within the abdominal cavity. 
*   It passes posterior to the common iliac vessels and lateral to the internal iliac vessels.

**In the Pelvis:**
*   It crosses the pelvic brim and runs downwards and forwards along the lateral wall of the true pelvis.
*   It lies anterosuperior to the obturator vessels and exits the pelvis by passing through the [[obturator foramen]] (specifically the obturator canal) to enter the medial aspect of the thigh.

**In the Thigh:**
*   Within the obturator canal, the nerve divides into an **anterior division** and a **posterior division**.
*   These two divisions descend into the thigh and are anatomically separated by the [[adductor brevis]] muscle.

> [!warning] Diagram Alert
> Flowchart illustrating the course of the obturator nerve from the lumbar plexus through the lateral pelvic wall into the medial compartment of the thigh showing its anterior and posterior divisions

### Branches and Distribution

The distribution of the obturator nerve is neatly divided between its anterior and posterior divisions:

#### Anterior Division
*   **Course:** Passes downwards in front of the obturator externus muscle. It then descends behind the pectineus and adductor longus, but in front of the adductor brevis.
*   **Muscular Branches:** Supplies the adductor longus, gracilis, adductor brevis (if not supplied by the posterior division), and sometimes the pectineus.
*   **Articular Branches:** Supplies the hip joint.
*   **Vascular & Cutaneous Branches:** Contributes to the subsartorial plexus to supply the skin on the medial side of the thigh and gives vascular branches to the femoral artery.

#### Posterior Division
*   **Course:** Pierces the obturator externus muscle and passes behind the adductor brevis and in front of the [[adductor magnus]].
*   **Muscular Branches:** Supplies the obturator externus and the adductor (pubic) part of the adductor magnus.
*   **Articular Branches:** Descends through the adductor canal as a thin genicular branch, pierces the oblique popliteal ligament, and supplies the capsule and cruciate ligaments of the knee joint.
*   **Vascular Branches:** Popliteal artery.

#### Summary of Muscle Innervation
| Division | Muscles Innervated | Articular/Vascular Branches |
| :--- | :--- | :--- |
| **Anterior Division** | Adductor longus, Gracilis, Adductor brevis, Pectineus (variable) | Hip joint, Femoral artery |
| **Posterior Division** | Obturator externus, Adductor magnus (adductor part) | Knee joint, Popliteal artery |

> **Mnemonic for Anterior Division Muscles:**
> **PAGA** 
> **P**ectineus (sometimes), **A**dductor longus, **G**racilis, **A**dductor brevis.

### Clinical Anatomy

*   **Testing the Nerve (Adductor Test):** The physician asks the supine patient to keep the lower limb abducted. The patient is then instructed to bring the thigh medially (adduction) against the resistance provided by the physician’s hand. Weakness indicates obturator nerve compromise.
*   **Nerve Injury:** A lesion to the obturator nerve leads to a markedly reduced ability to adduct the thigh at the hip joint.
*   **Referred Pain (Hip and Knee):** Because the obturator nerve (and the femoral nerve) supplies both the hip and the knee joints, pathological pain originating in the hip joint (e.g., osteoarthritis) can frequently be referred to the knee joint, and vice versa.
*   **Referred Pain (Pelvic Viscera):** An inflamed appendix (if in a pelvic position) or inflamed ovaries can irritate the adjacent obturator nerve as it runs along the lateral pelvic wall. This irritation causes referred pain localized to the medial side of the thigh.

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
