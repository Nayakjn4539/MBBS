---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 472
---

# **Conservation of Water Resources**

Conservation of water resources implies both the **<u>protection</u>** of existing water resources and the **<u>further building up</u>** of precious water reserves. 

### **Need for Water Conservation**
*   **Declining rainfall:** There is a general declining trend in natural rainfall.
*   **Urbanization & Industrialization:** Rapid population shifts have created an unprecedented demand for water.
*   **Shrinking surface sources:** Rivers, ponds, and lakes are rapidly drying up, placing excessive pressure on sub-soil (underground) water resources.
*   **Over-extraction:** The rate of water extraction, heavily driven by agriculture dependent on tube wells, far exceeds the natural replenishment and recharge from rainfall. This causes an alarming drop in sub-soil water levels around cities.

### **Key Strategies for Water Conservation**

**1. Prevention of Wastage**
*   **Awareness:** Wide-spread community awareness must be developed regarding the economical use of water.
*   **Habit Modification:** Domestic consumption can be drastically reduced by cultivating better personal habits in kitchens and bathrooms (e.g., consciously avoiding the free running of water from taps).
*   **Efficient Management:** Proper water management policies at the community level substantially reduce the total water requirement.

**2. Water Harvesting**
*   **Concept:** A simple, innovative approach to preserve and build up underground water reserves, especially crucial in urban and semi-urban areas where tube wells draw massive quantities of water.
*   **Diversion of Runoff:** Instead of allowing vast quantities of rainwater to be uselessly discharged into drains, runoff from rooftops and courtyards is actively diverted into soaking pits or trenches. 
*   **Recharging Existing Sources:** The collected water is cleaned, filtered, and diverted into existing wells or tube wells.

**Mechanism of a Rainwater Harvesting Pit**
A suitably large pit is constructed to filter and channel the water. 
*   **Layers:** The pit is filled in sequential layers with big stones, followed by gravel, and finally sand. 
*   **Piping:** Rainwater collected from rooftops is brought into this pit using PVC pipes. 
*   **Filtration & Recharge:** As the water passes through the layers, it gets filtered. It then travels through a PVC pipe connected at the bottom of the pit directly into a nearby well or tube well.

> [!warning] Diagram Alert
> Cross-section of a rainwater harvesting system showing rooftop collection, the layered soaking pit (sand, gravel, stones), and the connection to an underground tube well

---

### **Mnemonic to remember the layers of a Harvesting Pit**
To remember the filtration layers from bottom to top: **S**uper **G**ood **S**oaking!
*   **S**tones (Big stones at the bottom)
*   **G**ravel (Middle layer)
*   **S**and (Top layer)

---

### **Public Health & Clinical Relevance**
*   **Dilution of Toxins:** Maintaining a healthy underground water table through conservation prevents the over-concentration of deep-soil inorganic toxins like **fluoride and arsenic**, thereby preventing outbreaks of endemic fluorosis and arsenicosis.
*   **Prevention of Water-Washed Diseases:** Severe water scarcity forces communities to compromise on basic personal hygiene (like handwashing and bathing), leading to rapid outbreaks of water-washed diseases such as **scabies, trachoma, and bacillary dysentery**. Conservation ensures sufficient water volume is available for domestic hygiene routines.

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
