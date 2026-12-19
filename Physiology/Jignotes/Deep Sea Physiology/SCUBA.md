---
status: pending
tags: []
subject: Physiology
topic: Deep Sea Physiology
up: 585
---

# SCUBA

### SCUBA Overview
Prior to the 1940s, deep sea diving relied predominantly on a diving helmet connected to a surface hose that pumped air down to the diver. In 1943, the French explorer Jacques Cousteau popularized a revolutionary self-contained underwater breathing apparatus, widely known today as SCUBA. 

### The Open-Circuit Demand System
The most widely utilized type of SCUBA in over 99% of sports and commercial diving operations is the open-circuit demand system. This self-contained setup allows the diver to breathe underwater without a surface connection and consists of four primary components:

| Component | Function / Description |
| :--- | :--- |
| **Compressed Air Tanks** | One or multiple tanks containing compressed air or a specialized breathing mixture. |
| **First-Stage Reducing Valve** | A valve designed to reduce the extremely high pressure originating from the tanks down to a manageable low pressure level. |
| **Demand Valve and Exhalation Valve** | A combination valve system that allows air to be drawn into the lungs via slight negative pressure during inhalation, and then exhaled directly into the sea at a pressure slightly positive compared to the surrounding water. |
| **Mask and Tube System** | A facial interface and hosing designed to maintain a very small dead space to prevent carbon dioxide accumulation. |

> [!warning] Diagram Alert
> Schematic showing the four main components of an open-circuit demand SCUBA system connected to a diver

***Mnemonic for SCUBA components***: **T**anks **R**equire **D**emand **M**asks
*   **T**anks (compressed air)
*   **R**educing valve (first-stage reducing valve)
*   **D**emand/exhalation valve
*   **M**ask and tube system

### Physiological Hazards of Deep Sea Diving
When utilizing SCUBA equipment at significant depths, the human body is exposed to extreme hyperbaric conditions that can trigger severe physiological and neurological alterations. 

*   **[[Oxygen Toxicity]]**: At profound depths, the partial pressure of oxygen (Po2) increases dramatically, and the hemoglobin-oxygen buffer mechanism fails to keep tissue Po2 in a safe range. Breathing a standard 21% oxygen mixture (air) at a depth of 700 feet (about 22 atm pressure) delivers a Po2 to the lungs exceeding 4 atm, which can induce violent seizures in as little as 30 minutes. To prevent this toxicity, deep dives require specialized breathing mixtures with drastically reduced oxygen concentrations, such as a 1% oxygen mixture.
*   **[[Decompression Sickness]] (Caisson's Disease)**: If a diver ascends to the surface too rapidly, dissolved gases come out of solution and form bubbles in the tissues, joints, and bloodstream. This life-threatening condition requires prompt treatment utilizing quick recompression followed by slow decompression, often incorporating hyperbaric oxygen therapy.
*   **[[Nitrogen Narcosis]]**: High partial pressures of nitrogen exert an anesthetic-like effect on the central nervous system, severely impairing judgment, cognitive function, and motor skills during deep dives.
*   **[[High-Pressure Nervous Syndrome]]**: A neurological condition marked by tremors and altered central nervous system activity, caused by the direct physical effects of extreme hydrostatic pressure on nerve cell membranes.
*   **[[Air Embolism]]**: A potentially fatal hazard that can occur if a diver holds their breath during ascent, leading to pulmonary expansion and the introduction of gas bubbles into the arterial circulation.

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
