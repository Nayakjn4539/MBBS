---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1528
---

# Braggpaul method

### Braggpaul Method of Artificial Ventilation

**Definition**
The Braggpaul method is a mechanical technique of artificial ventilation designed to assist or stimulate respiration in a subject suffering from respiratory arrest. 

**Apparatus Used**
The device fundamentally requires two main components:
*   **Hollow elastic bag:** A specialized rubber bag designed to encircle the patient's torso.
*   **Mechanical pump:** An automated or manually operated pump connected to the bag to rapidly alternate between states of inflation and deflation.

**Mechanism of Action**
Unlike modern positive-pressure ventilators that blow air directly into the airway, the Braggpaul method works via external compression of the thoracic cavity. 

*   **Application:** The hollow elastic rubber bag is securely wrapped around the patient's chest. 
*   **Expiration (Forced Phase):** The mechanical pump actively inflates the rubber bag. As the bag expands, it tightly compresses the chest wall. This external compression decreases the thoracic volume, which consequently increases intrathoracic pressure and forcefully expels air out of the [[Anantomical development of lungs|lungs]].
*   **Inspiration (Passive Phase):** The pump releases the pressure, instantly deflating the rubber bag. The chest passively enlarges and returns to its resting state due to the natural elastic recoil of the thoracic cage. This expansion drops the intrathoracic pressure below atmospheric levels, drawing fresh air into the lungs.

> [!warning] Diagram Alert
> a schematic showing the Braggpaul method apparatus with a hollow elastic rubber bag wrapped around a patient's chest, connected to a pump illustrating the inflation (expiration) and deflation (inspiration) phases

**Key Characteristics**
*   **Non-invasive:** Does not require [[endotracheal intubation]].
*   **Passive Inspiration:** Relies entirely on the natural elastic recoil of the chest for drawing air in, making it effective only if the patient has a compliant and intact chest wall. 

**Mnemonic to Remember the Mechanism**
**BRAGG**
**B**ag (hollow, elastic) wrapped around the chest
**R**elease of pressure allows passive inspiration
**A**ir is expelled during active inflation of the bag
**G**enerates rhythmic breathing mechanically
**G**irth of the chest is compressed to force expiration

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
