---
status: pending
tags: []
subject: Physiology
topic: Transport Of Gases In Blood
up: 553
---

# Chloride Shift

The **Chloride Shift**, also widely known as the **Hamburger phenomenon**, is a critical physiological mechanism that occurs within red blood cells (RBCs) during the transport of carbon dioxide (CO2) from peripheral tissues to the lungs. 

#### Mechanism of the Chloride Shift (Tissue Capillaries)
When cellular metabolism generates carbon dioxide, it diffuses from the tissues into the [[Blood|blood plasma]] and subsequently enters the red blood cells. The step-by-step mechanism of the shift is as follows:

1. **Hydration of CO2:** Inside the [[Hemoglobin|erythrocyte]], carbon dioxide combines with water (H2O) to form carbonic acid (H2CO3). This reaction is rapidly catalyzed by the abundant intracellular enzyme **carbonic anhydrase**.
2. **Dissociation:** Carbonic acid is unstable and quickly dissociates into [[Chemical acid-base buffer systems|hydrogen ions]] (H+) and **bicarbonate ions** (HCO3-).
   * *Reaction:* CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3-
3. **Buffering:** The free hydrogen ions are buffered by binding to deoxyhemoglobin (which is a better buffer than oxyhemoglobin, a concept tied to the [[Haldane effect]]).
4. **The Shift:** As the intracellular concentration of bicarbonate ions builds up, HCO3- diffuses out of the red blood cells and into the blood plasma along its concentration gradient. 
5. **Electrical Neutrality:** To maintain electrical neutrality across the cell membrane, **chloride ions** (Cl-) from the plasma diffuse *into* the cell to replace the exiting negative bicarbonate ions. This direct exchange is the core of the Chloride Shift.

> [!warning] Diagram Alert
> flowchart showing carbon dioxide entering the red blood cell converting to bicarbonate and swapping with chloride ions at the tissue level

#### Physiological Significance
The Chloride Shift is not merely an ion exchange; it exerts several vital physiological effects on blood dynamics:

* **Maximized CO2 Transport:** By continuously moving bicarbonate ions out of the red blood cells, the chemical equilibrium is pushed forward, allowing the blood to continuously absorb and transport large amounts of tissue CO2 in the form of plasma bicarbonate.
* **Increased Venous Hematocrit:** The influx of chloride ions into the RBC is osmotically active. This increased intracellular osmolarity draws water into the cell via osmosis. Consequently, RBCs swell slightly in venous circulation, which is the primary reason why the **hematocrit** of venous blood is approximately 3% higher than that of arterial blood.

#### The Reverse Chloride Shift (Pulmonary Capillaries)
When venous blood reaches the pulmonary circulation, the entire process runs in reverse to facilitate the exhalation of CO2.

* Oxygen diffuses into the RBCs and binds to hemoglobin, causing it to release the buffered hydrogen ions (H+).
* The falling intracellular HCO3- concentration pulls bicarbonate ions back *into* the RBC from the plasma.
* To maintain electrical balance, chloride ions shift back *out* into the plasma.
* Intracellular HCO3- combines with H+ to form carbonic acid, which carbonic anhydrase converts back into water and carbon dioxide. The CO2 diffuses into the [[alveoli]] to be exhaled.

#### Comparison Table: Peripheral vs. Pulmonary Capillaries

| Feature | Systemic/Peripheral Capillaries | Pulmonary Capillaries (Lungs) |
| :--- | :--- | :--- |
| **Direction of CO2** | Tissues → RBC | RBC → Alveoli |
| **Direction of HCO3-** | RBC → Blood plasma | Blood plasma → RBC |
| **Direction of Cl-** | Blood plasma → RBC (**Chloride Shift**) | RBC → Blood plasma (**Reverse Shift**) |
| **RBC Volume** | Swells (Water moves in) | Shrinks (Water moves out) |
| **Hematocrit Effect** | Higher in venous blood | Lower in arterial blood |

#### Mnemonic for the Chloride Shift
To remember the movement of Chloride during the Hamburger phenomenon at the tissue level, think of the phrase: 
**"Chloride IN the cell is a WIN for CO2 transport!"** 
*(At the tissues, Chloride goes **IN**, Bicarbonate goes **OUT**, pulling Water **IN**, making the RBCs swell).*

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
