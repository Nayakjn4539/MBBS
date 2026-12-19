---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1531
---

### Rahn-Otis Method

**Definition:** The Rahn-Otis method is a highly effective physiological procedure utilized for the *continuous sampling* of alveolar air by collecting the end-tidal volume during the respiratory cycle. 

#### Procedure and Mechanism
*   **Equipment Setup:** The subject breathes normally through a specialized mouthpiece that is equipped with distinct inspiratory valves and expiratory valves.
*   **Collection Phase:** As the subject exhales, the apparatus specifically isolates and collects a sample of the **end-tidal volume**. 
    *   *Physiological Basis:* The gas expelled at the very end of a normal expiration (end-tidal) represents pure alveolar gas that has actively participated in pulmonary gas exchange.
*   **Analysis:** The collected end-tidal samples are continuously fed directly into gas analyzers to measure the exact concentrations and partial pressures of respiratory gases.

> [!warning] Diagram Alert
> Schematic representation of the Rahn-Otis apparatus showing the patient breathing through a mouthpiece with inspiratory and expiratory one-way valves, with the expiratory port routing end-tidal gas into continuous gas analyzers

#### Comparison of Alveolar Air Sampling Methods
For clinical physiology exams, it is crucial to distinguish the continuous Rahn-Otis method from the classical single-breath method:

| Feature | Rahn-Otis Method | [[Haldane-Priestley Method]] |
| :--- | :--- | :--- |
| **Sampling Type** | Continuous sampling | Single, discontinuous sample |
| **Breathing Pattern** | Normal breathing | Requires a forced expiration through a long narrow tube |
| **Sample Captured** | End-tidal volume via valved mouthpiece | The last portion of expelled air isolated manually |
| **Analysis** | Passed directly into gas analyzers | Withdrawn via a side tube for batch analysis |

#### Physiological and Clinical Significance
*   **Real-time Monitoring:** Because the sampling is continuous, it provides a dynamic, breath-by-breath assessment of [[alveolar ventilation]] and gas exchange efficiency.
*   **Alveolar Gas Pressures:** It aids in accurately and non-invasively determining the alveolar partial pressure of oxygen ($P_AO_2$) and the alveolar partial pressure of carbon dioxide ($P_ACO_2$).

#### Mnemonic
To easily remember the core difference between the major alveolar sampling methods:
**R**ahn-**O**tis = **R**ecords **O**ngoing (Continuous end-tidal sampling).
**H**aldane-**P**riestley = **H**ard **P**uff (Requires a forced expiration).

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
