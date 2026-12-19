---
status: pending
tags: []
subject: Radiology
topic: Radiotherapy
up: 246
---

# Cell Cycle Sensitivity to Radiation

# Cell Cycle Sensitivity to Radiation in Radiotherapy

## The Core Principle: Law of Bergonié and Tribondeau
To truly grasp why different phases of the cell cycle react differently to radiation therapy, it is essential to first understand the foundational **Law of Bergonié and Tribondeau**. This radiological law dictates that the radiosensitivity of a tissue is directly proportional to its reproductive capacity and inversely proportional to its degree of differentiation.

*   **Most Radiosensitive Cells:** Tissues that possess a maximum number of undifferentiated cells, are well-nourished, highly metabolically active, and undergoing active mitosis are the most vulnerable to radiation.
*   **Least Radiosensitive (Radioresistant) Cells:** Cells that are fully mature, highly differentiated, and quiescent (in a resting, non-dividing state) are the hardest to destroy with radiation.

## Radiosensitivity Across the Cell Cycle
The vulnerability of a cancer cell to radiation is not constant; it fluctuates significantly depending on the exact stage of the cell cycle the cell is in when the radiation beam hits. 

### The Most Radiosensitive Phases: G2-M Junction and M Phase
*   **M Phase (Mitosis):** This active division phase is the **most radiosensitive** portion of the entire cell cycle. 
*   **G2-M Junction:** The transition period immediately preceding active cell division is incredibly sensitive to ionizing radiation.
*   *Pathophysiological Explanation:* During active mitosis, the cell's structural energy is completely devoted to division. The nuclear membrane breaks down, and the chromatin becomes highly condensed. Because the DNA is exposed and the cell's repair machinery is offline, radiation-induced double-strand DNA breaks are catastrophic. The cell cannot repair these breaks before division completes, which rapidly leads to cell death.

### The Most Radioresistant Phase: S Phase
*   **S Phase (Synthetic Phase):** This is the **least radiosensitive** and consequently the **most radioresistant** phase of the cell cycle.
*   *Pathophysiological Explanation:* During the S phase, the cell is actively synthesizing a brand-new copy of its DNA. To accomplish this, the cell is flooded with a high concentration of active synthetic and DNA repair enzymes. If a radiation beam damages the DNA during this phase, these abundant, highly active enzymes immediately step in, identify the break, and repair the radiation-induced damage, allowing the cancer cell to survive the therapeutic attack.

*Memory Aid / Mnemonic!*
*   **M** stands for **M**ost Sensitive (**M**itosis / G2-**M**).
*   **S** stands for **S**turdy, **S**trong, and **S**urvivors (**S** Phase).

## Summary Table: Cell Cycle Phases and Radiosensitivity

| Cell Cycle Phase | Relative Radiosensitivity | Clinical Explanation |
| :--- | :--- | :--- |
| **M Phase (Mitosis) & G2-M Junction** | **Maximum (Most Sensitive)** | <br> • DNA is fully condensed and the cell is actively dividing. <br> • Cellular machinery is entirely focused on replication, not DNA repair. <br> • Ionizing radiation directly shatters exposed DNA, leading to rapid and irreversible cell death. |
| **S Phase (Synthetic Phase)** | **Minimum (Most Resistant)** | <br> • DNA is undergoing active replication. <br> • The nucleus contains an abundance of active synthetic and DNA repair enzymes. <br> • The cell possesses the immediate capacity to rapidly fix radiation-induced DNA breaks, heavily promoting cell survival. |

## Clinical Application: The Role of Reassortment in Fractionated Radiotherapy
In clinical oncology, delivering a single, massive dose of radiation is ineffective and highly toxic to normal tissues. Instead, the total therapeutic radiation dose is split into smaller, daily fractions. This strategy cleverly exploits the varying cell cycle sensitivities through a biological process known as **Reassortment**.

*   **The Initial Problem:** During the very first fraction of radiation, cancer cells that happen to be in the sturdy **S phase** will utilize their repair enzymes and survive the attack.
*   **The Solution (Reassortment):** By waiting a specific time window (usually 24 hours) before administering the next radiation fraction, these surviving S-phase cells are given time to naturally progress through the rest of the cell cycle.
*   **The Result:** By the time the patient receives their next radiation fraction, those previously resistant cells will have progressed and entered the highly vulnerable **M phase**. This strategic timing and constant reshuffling ensures maximum sequential cell death over the entire course of the radiotherapy regimen.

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
