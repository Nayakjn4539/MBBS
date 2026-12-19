---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 479
---

### **Soakage Pit**

**Definition and Purpose**
A **soakage pit** (or soak pit) is a cheap, simple, and highly sanitary method designed for the disposal of _**sullage**_ (wastewater originating from kitchens and bathrooms that does not contain human excreta). 

*   **Primary function:** It prevents the stagnation and spilling of wastewater along open streets, which otherwise leads to unhygienic conditions, offensive odors, and creates a highly favorable breeding source for mosquitoes. 
*   **Secondary function:** It acts as a highly effective device for rainwater harvesting and the recharging of underground groundwater reserves.

---

### **Site Selection Criteria**
Proper placement is critical to prevent contamination of drinking water sources and structural damage to housing:
1.  **Distance:** Must be constructed at least **10 meters** away from any well or source of drinking water.
2.  **Structural safety:** Should be situated away from the main walls of the house to prevent dampness and seepage.
3.  **Water table constraints:** The underground water table should not be very high. If subsoil water is present just 3 to 4 meters below ground level, this technology is not appropriate as it will not drain properly.

---

### **Dimensions and Construction Steps**

**1. Pit Excavation**
Dig a pit approximately **1 meter long, 1 meter broad, and 1 meter deep**. The bottom of the pit must have a slope of about 15 cm, with the direction of the slope angling _away_ from the house.

**2. The Four-Layer Filling System**
Divide the depth of the pit into four roughly equal parts. Fill the pit progressively from the bottom to the top as follows:

| Pit Depth Level | Filling Material Size | Mnemonic Keyword |
| :--- | :--- | :--- |
| **Lowermost part** | Stones or bricks the size of a **Coconut** | **C**ali |
| **Second part** | Stones or bricks the size of a big **Apple** | **A**lways |
| **Third part** | Stones the size of an average **Lemon** | **L**oves |
| **Uppermost part** | Construction of the **Inlet Chamber** | **I**nsects |

> **Mnemonic:** To remember the layers from bottom to top, just remember: **C A L I** (Like the state *Cali*fornia!) $\rightarrow$ **C**oconut, **A**pple, **L**emon, **I**nlet chamber.

**3. Constructing the Inlet Chamber**
*   Lay the foundation at the center using 4 bricks arranged with a gap of 5 cm between them, leaving a central open space of 12.5 x 12.5 cm (5" x 5").
*   Place a second layer of bricks directly over the first layer _without_ leaving any gaps between the joints. 
*   A third or fourth layer of bricks can be added depending on the slope of the drain connecting the house to the pit.

**4. Covering the Pit**
*   Take a 1 sq. meter **gunny cloth** with a central hole (the size of the inlet chamber) and cover the top stone layer.
*   Cover the gunny cloth with a similar-sized **polythene sheet** featuring a matching central hole.
*   Cover the polythene sheet entirely with soil and compact it well. Raise the top soil surface about 5 cm above the surrounding ground level.

**5. Drainage and Trap System**
*   **Drain:** Construct a _pucca_ (solid) drain 7 cm wide and 10 cm deep from the house's wastewater outlet to the inlet chamber. Maintain a downward slope of about 8 cm per meter. Cover the drain with flat bricks or stones without sealing the joints to prevent solid waste and rainwater entry.
*   **Trap:** Install a trap near the middle of the drain to catch suspended solid kitchen wastes before they can enter and clog the pit.
    *   *Dimensions:* Length 35 cm, breadth 25 cm, with a progressively sloping height (25 cm at the beginning, 22.5 cm in the middle, and 20 cm at the end).
    *   Provide a partition in the middle with a 7.5 x 7.5 cm (3" x 3") hole at the bottom.
*   Place a flat stone cover over the trap and the inlet chamber.

> [!warning] Diagram Alert
> A cross-sectional view of a soakage pit demonstrating the progressive four layers of filling (coconut, apple, and lemon-sized stones), the central brick inlet chamber at the top, the protective gunny and polythene layers, and the connected drainage channel featuring a silt trap

---

### **Clinical and Public Health Relevance**
*   **Vector-Borne Disease Control:** Sullage stagnation is a notorious breeding ground for *Culex quinquefasciatus* mosquitoes. Efficient disposal of wastewater via soakage pits is a vital environmental control measure (source reduction) that breaks the chain of transmission for **Lymphatic Filariasis** and **Japanese Encephalitis**.
*   **Rural Sanitation:** In rural areas or urban slums where underground closed sewerage systems are economically or geographically unfeasible, the soakage pit acts as the primary defense against soil pollution and water-washed diseases.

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
