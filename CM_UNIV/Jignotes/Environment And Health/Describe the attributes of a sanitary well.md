---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 465
---

# Describe the attributes of a sanitary well

### Attributes of a Sanitary Well

> [!warning] Diagram Alert
> Cross-section of a sanitary well showing the lining, parapet, platform, drain, and hand-pump

A sanitary well is a well that is properly located, well-constructed, and protected against contamination to consistently yield a supply of safe and wholesome water. The essential attributes and construction standards of a sanitary well include the following components:

#### 1. Location
*   **Distance from Contamination:** The well must be located not less than 15 meters (50 feet) away from likely sources of contamination, such as latrines, cesspools, soakage pits, and manure heaps.
*   **Elevation:** It should be situated at a higher elevation with respect to possible sources of contamination to prevent surface water inflow.
*   **Accessibility:** It should be located within a 100-meter (100 yards) radius of the users' houses so that people are encouraged to use it.
*   **Surroundings:** There should be no trees nearby, as falling leaves can pollute open wells and roots can cause cracks in the well wall.

#### 2. Lining
*   **Depth:** The internal lining should be built of bricks or stones set in cement up to a depth of at least 6 meters (20 feet). This ensures that water enters from the bottom of the well and not from the potentially contaminated sides.
*   **Height:** The lining must be carried 60 to 90 cm (2 to 3 feet) above the ground level. 

#### 3. Parapet Wall
*   A parapet wall must be constructed up to a height of at least 70 to 75 cm (28 inches) above the ground level. This acts as a physical barrier against accidental falls and surface contamination.

#### 4. Platform
*   A cement-concrete platform must surround the well, extending at least 1 meter (3 feet) in all directions. 
*   It should have a gentle slope outwards toward the edges to prevent water stagnation.

#### 5. Drainage
*   **Circular Drain:** A pucca (cemented) circular drain should be built along the edges of the platform to collect spilled and dirty water.
*   **Lead-off Drain:** This spilled water must be channeled through a drain (15 to 30 meters long) to a public drain or a soakage pit located beyond the *cone of filtration* of the well.

#### 6. Covering
*   The top of the well should be completely closed with a cement-concrete cover. 
*   *Why?* The bulk of pollution is introduced directly through the open top, and covering it significantly improves the bacteriological quality of the water and prevents the growth of algae and fungi by blocking sunlight.

#### 7. Hand-Pump
*   The well should be equipped with a robust hand-pump or a motor pump to lift water in a completely sanitary manner.
*   The foundation of the pump requires special attention to prevent any leakage of wastewater back into the well.

#### 8. Consumer Responsibility & Maintenance
*   **Hygiene Practices:** Strict cleanliness must be maintained in the vicinity; activities like personal bathing, washing clothes, and washing animals near the well must be strictly prohibited.
*   **Separate Facilities:** Pucca washing places and animal watering tanks should be situated at a safe distance (e.g., 5 to 6 meters away) from the well.
*   **Chlorination:** Regular chlorination is essential to maintain bacteriological safety, particularly using bleaching powder (e.g., via the double-pot method).
*   **Quality Check:** The physical, chemical, and bacteriological quality of the water must conform to acceptable standards of safe drinking water.

---

### Summary of Measurements

| Attribute | Standard Measurement |
| :--- | :--- |
| **Safe Distance** | $\geq$ 15 meters from contamination sources |
| **Lining Depth** | $\geq$ 6 meters (20 feet) below ground |
| **Lining above ground**| 60 – 90 cm (2 – 3 feet) |
| **Parapet Height** | 70 – 75 cm (28 inches) |
| **Platform Width** | $\geq$ 1 meter (3 feet) in all directions |

---

### Mnemonic to Remember the Attributes

**<u>L</u>eaking <u>L</u>atrines <u>P</u>ollute <u>P</u>ools <u>D</u>uring <u>C</u>holera <u>H</u>avoc**
*   **L** = **L**ocation (>15m away)
*   **L** = **L**ining (6m deep)
*   **P** = **P**arapet wall (70-75cm high)
*   **P** = **P**latform (1m wide)
*   **D** = **D**rainage (Pucca drain leading to soak pit)
*   **C** = **C**overing (Concrete lid)
*   **H** = **H**and-pump

---

### Clinical & Public Health Relevance

*   **Disease Prevention (Sanitation Barrier):** An unprotected shallow well acts as a direct conduit for water-borne diseases like Typhoid, Cholera, and Viral Hepatitis A/E. Implementing sanitary well attributes breaks the fecal-oral transmission cycle (part of the *Sanitation Barrier*). 
*   **Eradication of Dracunculiasis:** Step wells (where people physically step into the water) were the primary source of Guinea worm (*Dracunculus medinensis*) transmission via infected cyclops. Converting open/step wells to sanitary wells with hand-pumps and concrete covers was a cornerstone strategy in the global eradication campaign for Guinea worm.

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
