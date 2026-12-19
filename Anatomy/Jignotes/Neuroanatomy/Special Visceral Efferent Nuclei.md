---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 964
---
# Special Visceral Efferent Nuclei

### Special Visceral Efferent (SVE) Nuclei

The **Special Visceral Efferent (SVE)** column, also known as the **branchial efferent column**, is a specialized motor column in the brainstem and upper spinal cord. These nuclei give origin to motor nerve fibers that supply the striated muscles derived from the embryonic [[Pharyngeal arches]]. 

Despite being skeletal (striated) muscles, they are classified as "visceral" because of their embryological association with the visceral/branchial structures of the head and neck.

#### 1. Motor Nucleus of the Trigeminal Nerve (CN V)
*   **Location:** Situated in the upper part of the [[Pons]].
*   **Embryological Origin:** Derived from the 1st pharyngeal arch.
*   **Muscles Supplied:** 
    *   **Muscles of mastication:** Temporalis, masseter, medial pterygoid, and lateral pterygoid.
    *   **Other muscles:** Tensor tympani, tensor veli palatini, mylohyoid, and the anterior belly of the digastric.

#### 2. Motor Nucleus of the Facial Nerve (CN VII)
*   **Location:** Situated in the lower part of the pons. 
*   **Embryological Origin:** Derived from the 2nd pharyngeal arch.
*   **Muscles Supplied:** 
    *   **Muscles of facial expression**
    *   **Other muscles:** Stapedius muscle (dampens excessive vibrations of the stapes), posterior belly of the digastric, and the stylohyoid muscle.

#### 3. [[Nucleus ambiguus]] (CN IX, X, cranial part of XI)
*   **Location:** Forms an elongated column deep within the reticular formation of the [[Medulla oblongata]] (spanning both its open and closed parts).
*   **Embryological Origin:** Derived from the 3rd, 4th, and 6th pharyngeal arches.
*   **Muscles Supplied:** 
    *   **Via Glossopharyngeal nerve (CN IX):** Supplies the stylopharyngeus muscle (elevates the larynx).
    *   **Via Vagus nerve (CN X) and Cranial Accessory nerve (CN XI):** Supplies the muscles of the soft palate (except tensor veli palatini), muscles of the pharynx (except stylopharyngeus), and the intrinsic muscles of the larynx (e.g., cricothyroid, posterior cricoarytenoid).

#### 4. Spinal Nucleus of the Accessory Nerve (Spinal part of CN XI)
*   **Location:** Located in the anterior gray column of the upper five cervical segments of the spinal cord (C1-C5).
*   **Embryological Origin:** Traditionally grouped with SVE nuclei because it supplies muscles developmentally related to the branchial arches. 
*   **Muscles Supplied:** Sternocleidomastoid and trapezius muscles.

---

### Summary of Special Visceral Efferent Nuclei

| Cranial Nerve | SVE Nucleus | Location | Target Muscles |
| :--- | :--- | :--- | :--- |
| **Trigeminal (CN V)** | Motor nucleus of V | Upper Pons | Muscles of mastication, tensor tympani, tensor veli palatini, mylohyoid, anterior belly of digastric |
| **[[Facial nerve]] (CN VII)** | Motor nucleus of VII | Lower Pons | Muscles of facial expression, stapedius, stylohyoid, posterior belly of digastric |
| **Glossopharyngeal (CN IX)** | Nucleus ambiguus (upper part) | Medulla | Stylopharyngeus |
| **Vagus (CN X)** | Nucleus ambiguus (middle part) | Medulla | Muscles of the pharynx, larynx, and soft palate |
| **Accessory (CN XI - Cranial)** | Nucleus ambiguus (lower part) | Medulla | Muscles of the pharynx, larynx, and soft palate (travels via vagus) |
| **Accessory (CN XI - Spinal)** | Spinal nucleus of XI | Upper Cervical Cord (C1-C5) | Sternocleidomastoid and trapezius |

> [!warning] Diagram Alert
> transverse sections of the brainstem showing the locations of the special visceral efferent nuclei within the pons and medulla oblongata

---

### Easy to Remember Mnemonics

*To remember which Cranial Nerves have SVE components:*
**"Five, Seven, Nine, Ten, Eleven - Branchial muscles go to heaven!"**
*(CN V, VII, IX, X, XI all supply the special branchial arch muscles).*

*To remember the Pharyngeal Arch to Cranial Nerve pairing:*
**"1, 2, 3, 4 takes 5, 7, 9, 10 to the floor!"**
*   Arch 1 = CN 5 (V)
*   Arch 2 = CN 7 (VII)
*   Arch 3 = CN 9 (IX)
*   Arch 4 & 6 = CN 10 (X)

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
