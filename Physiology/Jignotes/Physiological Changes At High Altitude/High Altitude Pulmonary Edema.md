---
status: pending
tags: []
subject: Physiology
topic: Physiological Changes At High Altitude
up: 572
---

# High Altitude Pulmonary Edema

### High Altitude Pulmonary Edema (HAPE)

**High Altitude Pulmonary Edema** is a severe, rapidly progressing, and potentially fatal form of high altitude illness. It typically occurs in susceptible individuals upon sudden exposure to high altitudes and the resulting severe hypoxia. It is characterized by the dangerous accumulation of fluid in the interstitial space and [[alveoli]] of the [[Anantomical development of lungs|lungs]].

#### Pathophysiology 

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiology of High Altitude Pulmonary Edema showing the progression from severe alveolar hypoxia to fluid extravasation into the alveoli

The exact mechanism of HAPE revolves around abnormal, uneven vascular responses to a low-oxygen environment:

1. **Alveolar Hypoxia**: Ascent to high altitude leads to a significant drop in inspired and alveolar PO2.
2. **Hypoxic Pulmonary Vasoconstriction**: In response to [[hypoxia]], the pulmonary arterioles constrict powerfully. 
3. **Patchy Constriction**: In individuals susceptible to HAPE, this vasoconstriction is highly uneven or patchy across different regions of the lungs.
4. **Local Hyperperfusion**: Because many vessels are severely constricted, the right ventricle forces the entire pulmonary blood flow through the remaining few unconstricted pulmonary vessels.
5. **Capillary Hypertension**: This forced flow dramatically increases the pulmonary capillary hydrostatic pressure in these localized, unconstricted areas.
6. **Fluid Extravasation**: The extreme local pressure damages the pulmonary capillary membrane, forcing fluid and eventually red blood cells out of the blood and into the interstitial space and alveoli, creating [[Hemodynamic Pulmonary Edema|pulmonary edema]].
7. **Alternative Neural Mechanism**: Hypoxic stimulation of the vasomotor center in the brainstem leads to massive sympathetic activity. This further elevates pulmonary capillary hydrostatic pressure, exacerbating the pulmonary edema.

#### Clinical Features
As fluid progressively fills the alveoli, gas exchange is severely compromised. The patient may present with:
*   Severe **[[Common Respiratory symptoms#Dyspnea|Dyspnea]]** (shortness of breath, even at rest)
*   Persistent **Cough**
*   Production of **Pink frothy sputum** (a classic hallmark of severe pulmonary edema)
*   Extreme fatigue, lethargy, and physical weakness
*   These symptoms often overlap with or follow signs of [[acute mountain sickness]] and [[high altitude cerebral edema]] (headache, confusion, palpitations).

#### Treatment and Management

*Mnemonic for HAPE Management:* **D-O-N**'t wait!
*   **D** - **Descent** to lower altitude.
*   **O** - **[[Oxygen therapy]]**.
*   **N** - **Nifedipine**.

| Management Strategy | Physiological Basis / Action |
| :--- | :--- |
| **Immediate Descent** | Moving to a lower altitude increases ambient PO2, which directly removes the hypoxic trigger driving the pulmonary vasoconstriction. |
| **Oxygen Therapy** | Prompt administration of 100% oxygen rapidly reverses hypoxia-induced vasoconstriction. It is highly effective and usually clears the pulmonary edema within hours. |
| **Hyperbaric Chamber** | If physical descent is impossible, placing the patient in a portable hyperbaric chamber artificially increases ambient pressure and PO2, effectively simulating a descent. |
| **Nifedipine** | A calcium channel blocker that acts as a potent vasodilator. It specifically lowers pulmonary artery pressure and relieves the elevated capillary hydrostatic pressure, reducing fluid leakage. |
| **[[Acetazolamide]]** | A carbonic anhydrase inhibitor used both prophylactically and therapeutically for high altitude illness. It promotes excretion of bicarbonate, creating a mild [[metabolic acidosis]] that stimulates respiration and increases arterial PO2. |
| **[[Glucocorticoids]]** | (e.g., [[Dexamethasone]]) sometimes administered in severe cases, especially when the condition is complicated by concurrent high altitude cerebral edema. |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
