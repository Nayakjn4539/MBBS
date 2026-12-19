---
status: pending
tags: []
subject: Physiology
topic: Deep Sea Physiology
up: 584
---

# Air Embolism

### Air Embolism in Deep Sea Physiology

> [!warning] Diagram Alert
> mechanism of nitrogen gas bubble formation and vascular occlusion during rapid ascent from a deep sea dive

**Pathophysiology of Air Embolism**
* Under the high barometric pressures experienced during deep sea diving, increased amounts of gases (predominantly nitrogen) dissolve into the body's tissues and bloodstream.
* If a diver ascends too rapidly, the sudden drop in ambient pressure causes these dissolved gases to rapidly come out of solution, forming gas bubbles.
* When these bubbles form directly within the [[blood vessels]], they create an air embolism. 
* An air embolism physically obstructs blood flow to vital organs, causing severe ischemia and potentially resulting in rapid death.

**Associated Manifestations of [[Decompression Sickness]] (Caisson's Disease)**
The formation of gas bubbles during rapid ascent does not only cause air embolism but also leads to a spectrum of life-threatening clinical manifestations collectively known as Caisson's disease or decompression sickness. Depending on the anatomical location of the bubbles, the features include:
* **In Blood vessels**: Air embolism leading to death.
* **In Joints**: Severe joint pain, clinically referred to as the bends.
* **In Lungs**: Pulmonary microvascular occlusion resulting in respiratory distress, clinically known as the chokes.
* **Across the Blood-brain barrier**: Excess nitrogen accumulation and bubble effects in the central nervous system lead to [[nitrogen narcosis]].

| Anatomical Location | Clinical Manifestation | Consequence |
| :--- | :--- | :--- |
| **Blood vessels** | Air embolism | Death |
| **Joints** | The Bends | Severe localized joint pain |
| **Lungs** | The Chokes | Respiratory distress |
| **[[Central Nervous System]]** | Nitrogen narcosis | Altered mental status |

**Management and Treatment**
The physiological basis of treating an air embolism and Caisson's disease involves forcefully driving the gas bubbles back into solution and safely eliminating them:
* **Recompression Therapy**: The definitive treatment is immediate, quick recompression of the patient in a hyperbaric chamber, which physically compresses the bubble size, followed by a slow, controlled decompression to allow gases to safely off-gas through the lungs.
* **Hyperbaric oxygen**: The administration of 100% hyperbaric oxygen is highly beneficial as it improves tissue oxygenation and accelerates the washout of nitrogen from the [[blood]].

**Mnemonic to Remember Gas Bubble Complications in Deep Sea Diving:**
**"B-C-A-N"**
* **B** - **Bends** (bubbles in joints)
* **C** - **Chokes** (bubbles in lungs)
* **A** - **Air Embolism** (bubbles in blood vessels causing death)
* **N** - **Nitrogen narcosis** (nitrogen crossing the blood-brain barrier)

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
