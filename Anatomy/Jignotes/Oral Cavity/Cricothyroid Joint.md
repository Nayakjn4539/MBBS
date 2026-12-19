---
status: pending
tags: []
subject: Anatomy
topic: Oral Cavity
up: 1171
---
# Cricothyroid Joint

**Type of Joint**
* It is a bilateral synovial joint located in the larynx. 

**Articulating Surfaces**
* **Thyroid Component:** The medial surface of the inferior cornu (horn) of the [[thyroid cartilage]].
* **Cricoid Component:** The corresponding articular facet on the posterolateral aspect of the cricoid cartilage.

> [!warning] Diagram Alert
> Anterolateral and lateral view of the larynx highlighting the articulation between the inferior horn of the thyroid cartilage and the cricoid cartilage

**Movements and Mechanics**
* The joint primarily permits a **rotatory (hinge-like) movement** around a transverse axis passing through both right and left cricothyroid joints.
* During contraction, the cricoid arch moves upwards towards the thyroid cartilage (or the thyroid cartilage tilts downwards towards the cricoid arch).
* This movement increases the distance between the anterior angle of the thyroid cartilage and the vocal processes of the arytenoid cartilages.
* The primary mechanical result is the stretching, elongation, and tension of the vocal cords (true vocal ligaments).

**Muscles Acting on the Joint**
The primary muscle operating this joint is the **Cricothyroid muscle**.
* **Action:** Acts as the main tensor of the vocal cords, which raises the pitch of the voice.
* **Nerve Supply:** Innervated by the external laryngeal nerve (a branch of the superior laryngeal nerve from the Vagus nerve).
* **Embryological Derivation:** It is derived from the mesoderm of the 4th pharyngeal arch.

*Mnemonic for Cricothyroid Muscle Characteristics:*
**"The 4 E's of Cricothyroid"**
1. **E**xternal laryngeal nerve supply.
2. **E**levates tension (Tensor of the vocal cords).
3. **E**xterior location (lies on the external surface of the larynx).
4. **E**mbryology: Derived from the 4th arch (unlike all other intrinsic laryngeal muscles, which are derived from the 6th arch and supplied by the recurrent laryngeal nerve).

**Associated Ligaments and Membranes**
| Structure | Anatomical Features |
| :--- | :--- |
| **Capsular Ligament** | Encloses the synovial articulation between the cricoid and thyroid cartilages. |
| **Cricothyroid (Cricovocal) Membrane** | Fibroelastic membrane connecting the thyroid, cricoid, and arytenoid cartilages. The upper, free, thickened margin of this membrane forms the vocal ligament. |

**Clinical Anatomy**
* **Cricothyrotomy:** In cases where a patient's upper airway is blocked above the level of the vocal folds (e.g., choking on a foreign body), the median cricothyroid membrane can be easily palpated in the midline of the neck. It is perforated in an emergency procedure (cricothyrotomy) to establish a direct and rapid artificial airway. 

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
