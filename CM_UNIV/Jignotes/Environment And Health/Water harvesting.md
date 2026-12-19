---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 478
---

### **Water Harvesting**

#### **Concept and Definition**
**Water harvesting** (or rainwater harvesting) is the systematic collection and diversion of rain runoff water for productive purposes and groundwater recharge, rather than allowing it to be discharged into drains and cause soil erosion. 

#### **Need for Water Conservation**
The urgent need for water harvesting stems from several modern ecological challenges:
1.  *Declining trends of rainfall* combined with rapid urbanization and industrialization.
2.  Over-extraction of groundwater via tube wells for domestic and agricultural consumption.
3.  Depletion of sub-soil water levels in and around cities, leading to a severe water crisis.

#### **Mechanism and Structural Design**
Instead of letting vast quantities of rainwater go to waste, it is diverted from rooftops and courtyards into specially designed **soaking pits or trenches**. 

**Steps in Filtration and Recharge:**
*   **Collection:** Rainwater is collected from rooftops and channeled using PVC pipes.
*   **Filtration Pit Construction:** Economic designs have been suggested by agencies like the **Central Ground Water Board (CGWB)** and **UNICEF**. A suitably large pit is dug and filled with purifying layers. 
*   **Layering (Bottom to Top):** 
    1.  **Big stones** (Base layer)
    2.  **Gravel** (Middle layer)
    3.  **Sand** (Top layer).
*   **Recharge:** The collected rainwater filters through these layers and travels through a PVC pipe connecting the bottom of the pit into a nearby well or tube well.

> [!warning] Diagram Alert
> A schematic cross-section of a house showing rainwater collected from the rooftop, flowing down a PVC pipe into an underground filtration pit layered with sand, gravel, and big stones, ultimately recharging an adjacent tube well.

#### **Key Advantages and Benefits**
*   **Preservation:** Preserves and builds up the underground water reserves in urban and semi-urban areas.
*   **Erosion Control:** Prevents valuable topsoil from washing away.
*   **Drought Mitigation:** Serves as a directly productive form of soil and water conservation, especially in semi-arid and drought-prone regions.

#### **Associated Health & Environmental Programs**
*   **Swajaldhara Program (Launched Dec 25, 2002):** A community-led participatory program that strictly encourages water conservation practices along with rainwater harvesting to ensure sustained drinking water supply in rural areas. 

#### **Public Health & Clinical Relevance**
A lack of safe water leads to major public health catastrophes, including outbreaks of water-borne diseases (cholera, typhoid, hepatitis A/E) and water-washed diseases (scabies, trachoma). By actively harvesting water, communities ensure a reliable and adequate supply of *potable water* throughout the year, which is the cornerstone for maintaining personal hygiene, proper sanitation, and reducing the incidence of severe diarrheal diseases and childhood mortality. 

---

### **Mnemonic to remember Water Harvesting** 
To remember the core concepts of water harvesting, use the funny and simple mnemonic: **"W.A.T.E.R."**

*   **W** - **W**aste prevention (Stops runoff from going into drains)
*   **A** - **A**quifer recharge (Builds up underground reserves)
*   **T** - **T**ube-well connection (Filtered water is diverted into existing wells)
*   **E** - **E**conomic designs (Promoted by CGWB & UNICEF)
*   **R** - **R**ooftops and courtyards (Primary sites for rainwater collection)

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
