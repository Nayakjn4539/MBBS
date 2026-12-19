---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 363
---

# Pectoralis Minor

The pectoralis minor is a thin, flat, and triangular muscle situated in the upper part of the chest. It lies entirely deep to the [[pectoralis major]] and forms a crucial anatomical and surgical landmark in the pectoral region and [[axilla]].

> [!warning] Diagram Alert
> Anterior view of the chest wall showing the pectoralis minor muscle with the pectoralis major reflected laterally

#### Origin, Insertion, Nerve Supply, and Action (OINA)

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the anterior surfaces of the 3rd, 4th, and 5th [[ribs]], near their costal cartilages, and from the intervening fascia. |
| **Insertion** | Converges superiorly and laterally to insert into the medial border and upper surface of the coracoid process of the [[scapula]]. |
| **Nerve Supply** | Innervated by both the medial pectoral nerve and the lateral pectoral nerve (branches of the brachial plexus). |
| **Action** | - Draws the scapula forward and downward (protraction), acting in synergy with the [[serratus anterior]].<br>- Depresses the point of the shoulder. |

#### Key Anatomical Relations and Significance

The pectoralis minor serves as a central "key" to the axilla, dividing and organizing several major neurovascular structures.

*   **Fascial Envelopment:** The muscle is enclosed by the [[clavipectoral fascia]]. A deep lamina of the [[pectoral fascia]] ascends to envelop the caudal border of the pectoralis minor and continues superiorly as the clavipectoral fascia up to the [[clavicle]].
*   **Division of the Axillary Artery:** The muscle crosses anterior to the [[axillary artery]], dividing it into three descriptive parts [i]:
    1.  **First part:** Located superior and medial to the pectoralis minor.
    2.  **Second part:** Located directly posterior (deep) to the pectoralis minor.
    3.  **Third part:** Located inferior and lateral to the pectoralis minor.
*   **Vascular Landmarks:** 
    *   The thoraco-acromial artery (a branch of the second part of the axillary artery) is closely related to the upper/medial margin of the muscle [i].
    *   The lateral thoracic artery courses along the lower/lateral margin of the muscle [i].
*   **Neural Landmarks:** The muscle lies immediately anterior to the cords of the brachial plexus [i].

> [!warning] Diagram Alert
> Sagittal cross-section of the axilla demonstrating the pectoralis minor dividing the axillary artery and lying anterior to the brachial plexus cords

#### Clinical Anatomy

*   **Surgical Landmark:** Due to its consistent relationship with the axillary vessels and the brachial plexus, the pectoralis minor is a primary landmark used by surgeons during axillary lymph node dissection (e.g., in [[breast cancer]] surgery) and neurovascular explorations.
*   **Poland's Syndrome:** A rare congenital anomaly characterized by the unilateral hypoplasia or complete absence of the pectoralis minor and the sternocostal head of the pectoralis major. This condition may also be associated with hypoplasia of the ipsilateral arm, breast hypoplasia, and syndactyly (webbed fingers) [i].

#### Mnemonics

*   **Origin:** "**3, 4, 5** keeps the scapula alive" — The pectoralis minor originates from ribs **3, 4, and 5**.
*   **Action:** "**P**ectoralis minor **P**ulls and **P**oints" — **P**ulls the scapula forward (protracts) and **P**oints the shoulder down (depresses).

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
