---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 535
---

# Superficial Cardiac Plexus

The Superficial cardiac plexus is a vital autonomic nerve network responsible for providing autonomic innervation to the heart. It acts in conjunction with the deep cardiac plexus to regulate the heart rate, force of contraction, and vascular tone of the coronary arteries.

#### Location and Relations
*   **Anatomical Position:** It is situated entirely outside the heart tissue, specifically located **below the [[arch of aorta]]**.
*   **Anterior Relation:** It lies intimately in front of the right pulmonary artery.

#### Formation and Roots
Unlike the deep cardiac plexus which receives a wide array of bilateral inputs, the superficial cardiac plexus is formed by only **two specific left-sided nerves**:
1.  **Sympathetic Root:** The superior cervical cardiac branch of the left [[sympathetic trunk]] (originating from the left superior cervical ganglion).
2.  **Parasympathetic Root:** The inferior cervical cardiac branch of the left [[vagus nerve]].

*(Note: All other cervical and thoracic cardiac nerves from both the sympathetic chains and vagus nerves on both the right and left sides bypass the superficial plexus to exclusively form the deep cardiac plexus).*

> [!warning] Diagram Alert
> Location and formation of the superficial and deep cardiac plexuses relative to the arch of aorta, right pulmonary artery, and tracheal bifurcation

#### Target Distribution
*   The superficial cardiac plexus forms a delicate network that continues downward to supply the cardiac musculature and the coronary vessels. 
*   It intimately communicates with the deep cardiac plexus, contributing functionally to the anterior coronary plexus and the left anterior pulmonary plexus.

#### Comparison: Superficial vs. Deep Cardiac Plexus
Understanding the anatomical distinctions between the two components of the cardiac plexus is a highly tested exam concept.

| Feature | Superficial Cardiac Plexus | Deep Cardiac Plexus |
| :--- | :--- | :--- |
| **Location** | Below the arch of aorta, in front of the right pulmonary artery | In front of the tracheal bifurcation (behind the arch of aorta) |
| **Sympathetic Roots** | **Only** the superior cervical cardiac branch of the left sympathetic trunk | All remaining cervical (middle and inferior) and thoracic (T2-T4) cardiac branches from both right and left sympathetic trunks |
| **Parasympathetic Roots** | **Only** the inferior cervical cardiac branch of the left vagus nerve | All other superior and inferior cervical cardiac branches from both right and left vagus nerves, plus recurrent laryngeal branches |

#### Mnemonic for Formation
To easily remember the two specific nerves that form the Superficial Cardiac Plexus, use the mnemonic **LS-LIV** (Imagine the heart *living* on the left):
*   **L**eft **S**uperior sympathetic branch
*   **L**eft **I**nferior **V**agus branch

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
