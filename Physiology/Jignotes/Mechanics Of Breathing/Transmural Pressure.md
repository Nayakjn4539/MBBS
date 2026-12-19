---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 531
---

# Transmural Pressure

### Concept of Transmural Pressure

In the study of the mechanics of breathing, pressures inside the [[Anantomical development of lungs|lungs]] and chest wall are referenced in relation to atmospheric pressure (which is conventionally assigned a value of 0 cm H2O). 

Transmural pressure is defined as the pressure difference across a physiological wall or surface. It is the fundamental force that determines the degree of expansion or collapse of the respiratory structures. 

**General Formula:**
*   **Transmural Pressure** = (Pressure *inside* the structure) - (Pressure *outside* the structure)

***Mnemonic:*** *Remember the rule **"I-M-O"** for calculating transmural pressures:*
***I**nside **M**inus **O**utside!*

---

### Key Transmural Pressures in the Respiratory System

There are three primary transmural pressures evaluated during respiration, corresponding to the lungs, the chest wall, and the combined respiratory system.

| Transmural Pressure Type | Abbreviation | Definition | Calculation (Inside - Outside) |
| :--- | :---: | :--- | :--- |
| **Transpulmonary pressure** | PL | The pressure difference across the lung wall. Also known as translung pressure. | [[Alveolar pressure]] (PA) - Pleural pressure (Ppl) |
| **Trans-chest wall pressure** | Pw | The pressure difference across the chest wall. | Pleural pressure (Ppl) - Atmospheric pressure (Pb) |
| **Transrespiratory system pressure** | Prs | The pressure difference across the entire [[Examination of the Newborn#Respiratory System\|respiratory system]] (lungs + chest wall). | Alveolar pressure (PA) - Atmospheric pressure (Pb) |

*Note: Alveolar pressure is often used interchangeably with intrapulmonary pressure, and atmospheric pressure is also referred to as barometric pressure.*

> [!warning] Diagram Alert
> Cross-section of the thoracic cavity showing the lungs, pleural space, and chest wall with arrows indicating Alveolar Pressure, Pleural Pressure, and Atmospheric Pressure to illustrate transmural gradients

---

### Detailed Breakdown of Individual Pressures

#### 1. Transpulmonary Pressure (PL)
*   **Significance:** It measures the force that keeps the lungs distended against their natural elastic recoil.
*   **Mechanism:** A **positive** transpulmonary pressure is required to keep the alveoli open and increase lung volume. During inspiration, the contraction of the diaphragm makes the pleural pressure more negative, which in turn increases the transpulmonary pressure, driving the expansion of the lungs.

#### 2. Trans-chest Wall Pressure (Pw)
*   **Significance:** It measures the force acting on the chest wall.
*   **Mechanism:** It represents the pressure difference between the pleural space and the environment. Since the natural tendency of the intact chest wall is to spring outward, it relies on changes in this gradient during the respiratory cycle to compress or expand.

#### 3. Transrespiratory System Pressure (Prs)
*   **Significance:** It represents the total pressure gradient required to overcome both the lung elastic recoil and the chest wall elastic recoil to move air.
*   **Mechanism:** At points of no airflow (such as end-inspiration and end-expiration), the pressure across the entire respiratory system is zero, meaning alveolar pressure has equilibrated with atmospheric pressure.

---

### Physiological Application: The Work of Breathing

The concept of transmural pressure is essential for understanding the [[work of breathing]] and the interaction of lung and chest wall forces.

*   **At Functional Residual Capacity (FRC):**
    *   This is the resting volume of the lungs at the end of a normal expiration.
    *   At FRC, the inward elastic recoil of the lungs is exactly balanced by the outward recoil of the chest wall.
    *   The transrespiratory system pressure (Prs) is exactly **0 cm H2O**.
    *   The respiratory muscles are completely relaxed.

*   **During Inspiration:**
    *   Muscular work must be performed to expand the thoracic cavity.
    *   This work creates a greater transpulmonary pressure necessary to overcome both the inward elastic recoil of the lungs and the [[airway resistance]].
    *   **Work (W)** can be mathematically expressed as the product of the transpulmonary pressure (P) and the change in lung volume (Î”V):  
        **W = P Ã— Î”V**

> [!warning] Diagram Alert
> Relaxation pressure-volume curve of the lung, chest wall, and total respiratory system showing the intersection point at Functional Residual Capacity (FRC) where the transmural pressure across the respiratory system is zero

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
