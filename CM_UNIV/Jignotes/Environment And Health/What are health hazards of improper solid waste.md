---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 443
---

# What are health hazards of improper solid waste

### Health Hazards of Improper Solid Waste Disposal

Solid waste (refuse) includes discarded materials arising from human habitation, such as garbage (food waste), rubbish (paper, plastic, metal), ash, and animal dung. If allowed to accumulate improperly, solid waste becomes a massive health hazard to the community. 

**Mnemonic to remember the hazards: P-R-O-W-L**
*   **<u>P</u>athogens:** Pathogenic organisms are conveyed back to human food and water via flies and dust, propagating alimentary infections.
*   **<u>R</u>odents & Vermin:** Waste accumulation strongly attracts rodents, feral dogs, and other vermin, serving as a thriving breeding ground for disease vectors.
*   **<u>O</u>dour & Sight Nuisance:** Heaps of decaying refuse present an unsightly appearance and emit unbearable foul odours, severely impacting social and mental well-being.
*   **<u>W</u>ater & Soil Pollution (Leachate):** Continuous dumping of unsorted waste leads to chemical reactions that release **leachate**—a highly toxic liquid (often considered more toxic than arsenic) that seeps through the subsoil and contaminates groundwater. 
*   **<u>L</u>ocale for Flies & Mosquitoes:** Decomposing solid waste greatly favours the breeding of houseflies and mosquitoes, elevating the incidence of vector-borne diseases. Furthermore, dry refuse poses an inherent risk of catching fire.

*Clinical Relevance:*
Improper solid waste disposal is directly correlated with a high incidence of gastrointestinal infections (typhoid, cholera, bacillary dysentery) and vector-borne diseases (malaria, filariasis, dengue) because it sustains the very environment required for vector and pathogen proliferation.

---

### Methods of Solid Waste Management

There is no single method of refuse disposal that is universally suitable. The choice is governed by cost, land availability, and labour.

#### 1. Dumping (Open Dumping)
Refuse is dumped into low-lying areas, relying on bacterial action to gradually decrease its volume and convert it into humus.
*   *Drawbacks:* Highly insanitary. It exposes waste to flies and rodents, disperses loose refuse via wind, and pollutes surface and groundwater. 
*   *Note:* The WHO Expert Committee strongly condemned dumping as a severe public health hazard that should be outlawed.

#### 2. Controlled Tipping (Sanitary Landfill)
This is the **most satisfactory method** where suitable land is available. Refuse is placed in a prepared area, compacted, and covered with a layer of excavated earth at the end of each working day. 
*   *Decomposition:* Chemical, bacteriological, and physical changes occur. The temperature within the buried mass rises to over 60°C within 7 days, effectively killing all pathogens. It takes 4 to 6 months for complete decomposition into an innocuous mass.
*   *Techniques:*
    *   **Trench Method:** Used where level ground is available. Trenches 2–3 metres deep and 4–12 metres wide are dug. 
    *   **Ramp Method:** Best suited for moderately sloping terrain.
    *   **Area Method:** Utilized for filling land depressions, disused quarries, and clay pits. Refuse is packed in uniform layers and sealed with mud.

> [!warning] Diagram Alert
> Cross-sectional diagram illustrating the layers of a sanitary landfill (trench method) showing compacted solid waste covered by daily earth cover and final topsoil.

#### 3. Incineration
Refuse is disposed of hygienically by burning it at high temperatures (around 1000°C), a dry oxidation process.
*   *Indications:* The method of choice when suitable land is completely unavailable and specifically for dangerous **hospital/biomedical waste**.
*   *Advantages:* Causes a drastic reduction in waste volume and weight.
*   *Disadvantages:* Often impractical in developing countries because municipal refuse contains high proportions of fine ash and moisture, requiring preliminary separation. Burning also results in the loss of potential manure. 

#### 4. Composting
An integrated method for the combined disposal of refuse and night soil (excreta) or sludge. Under bacterial action, organic matter breaks down to form a stable, humus-like material called *compost*, which possesses immense manurial value. Heat generated during the process (above 60°C) destroys fly eggs, larvae, and pathogens.

| Method | Characteristics |
| :--- | :--- |
| **Bangalore Method** <br>*(Anaerobic / Hot Fermentation)* | Trenches are dug and filled with alternating layers of refuse (15 cm) and night soil (5 cm). The top layer is refuse (at least 25 cm) and sealed with excavated earth. Decomposition completes in **4 to 6 months**. Recommended for town wastes. |
| **Indore Method** <br>*(Aerobic / Mechanical)* | Refuse is salvaged, pulverized (particle size <5 cm), mixed with sewage or night soil, and aerated by frequently turning the compost mass. The process is highly expedited, completing in just **4 to 6 weeks**. |

#### 5. Manure Pits
The most effective and simple method for refuse disposal in **rural areas**.
*   Individual households dig small pits and indiscriminately dump garbage, cattle dung, straw, and leaves, covering them with earth after each day's dumping.
*   Typically, two pits are utilized. When one is closed, the other is used. Refuse converts into agricultural manure within 5 to 6 months.

#### 6. Burial
Ideal for **small camps** or temporary gatherings.
*   A trench 1.5 metres wide and 2 metres deep is excavated.
*   Refuse is dumped and covered with 20 to 30 cm of earth daily. Once the level reaches 40 cm from the ground level, the trench is completely sealed with earth, compacted, and a new trench is dug. The contents can be retrieved and used as manure after 4 to 6 months.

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
