---
status: pending
tags: []
subject: Physiology
topic: Transport Of Gases In Blood
up: 554
---

# Haldane Effect

#### Definition
The Haldane effect refers to a physiological phenomenon in respiratory physiology where the oxygenation of [[blood]] in the [[Anantomical development of lungs|lungs]] displaces carbon dioxide ($CO_2$) from [[hemoglobin]], thereby increasing the removal of $CO_2$ from the body. Discovered by the physiologist John Scott Haldane, this effect explains how the binding of oxygen ($O_2$) alters the chemical properties of hemoglobin to optimize $CO_2$ exhalation. 

#### Mechanism of Action
When venous blood enters the pulmonary capillaries, the partial pressure of oxygen ($PO_2$) is high, driving $O_2$ to bind to hemoglobin. This binding triggers the Haldane effect through two distinct biochemical mechanisms:

1. **Decreased Affinity for Carbamino Compounds**
   * Deoxygenated hemoglobin has a much higher affinity for $CO_2$ than oxygenated hemoglobin.
   * When $O_2$ binds to hemoglobin, the molecule undergoes a conformational change and becomes a stronger acid. This highly acidic state significantly reduces its ability to bind with $CO_2$ to form carbaminohemoglobin. 
   * As a result, the $CO_2$ directly bound to the amino groups of the hemoglobin molecule is displaced and diffuses into the [[alveoli]].

2. **Release of Hydrogen Ions ($H^+$) and Bicarbonate Conversion**
   * Because oxygenated hemoglobin acts as a stronger acid, it releases excess [[Chemical acid-base buffer systems\|hydrogen ions]] ($H^+$) into the intracellular fluid of the [[Red Cells|erythrocytes]].
   * These free $H^+$ ions quickly bind with circulating bicarbonate ions ($HCO_3^-$) to form carbonic acid ($H_2CO_3$).
   * Under the catalytic influence of the enzyme carbonic anhydrase, the carbonic acid rapidly dissociates into water ($H_2O$) and $CO_2$.
   * The newly generated $CO_2$ diffuses out of the blood plasma into the alveoli to be expelled during expiration.

> [!warning] Diagram Alert
> A flowchart showing Oxygen binding to Hemoglobin in the pulmonary capillaries, leading to a conformational change that releases bound CO2 and H+ ions, tracking the H+ ions as they combine with Bicarbonate to form Carbonic acid, which dissociates into Water and CO2 for alveolar exhalation

#### Physiological Significance
* **Doubling $CO_2$ Clearance:** The Haldane effect is quantitatively crucial for normal gas transport. It effectively doubles the amount of $CO_2$ released from the blood in the lungs compared to what would be released strictly due to the pressure gradient of $CO_2$ alone.
* **Maintenance of Blood pH:** By facilitating the conversion of bicarbonate ions back into $CO_2$ gas for exhalation, the Haldane effect limits extreme shifts in [[Acid Base Equillibrium|blood pH]]. It helps maintain the normal acid-base balance, returning the slightly more acidic venous blood (pH ~ 7.37) back to the normal arterial baseline (pH ~ 7.41) as it leaves the lungs.

#### Differences Between the Haldane Effect and the [[Bohr Effect]]
The Haldane effect and the Bohr effect are physiological inverses of one another. Together, they form a highly efficient cycle that maximizes oxygen delivery and carbon dioxide removal.

| Feature | Haldane Effect | Bohr Effect |
| :--- | :--- | :--- |
| **Primary Location** | Lungs ([[pulmonary circulation]]) | Body tissues (systemic circulation) |
| **Trigger / Driving Factor** | Increased $O_2$ binding to hemoglobin | Increased $CO_2$ and $H^+$ levels in blood |
| **Hemoglobin Affinity** | Decreased affinity for $CO_2$ | Decreased affinity for $O_2$ |
| **Resulting Action** | Promotes unloading of $CO_2$ into alveoli | Promotes unloading of $O_2$ into peripheral tissues |

#### Mnemonic
To easily distinguish between the two effects and where they occur, remember:
* **HAL**dane happens in the **HAL**veoli (Alveoli/Lungs) â€” helps **Hale** (exhale) $CO_2$.
* **BOHR** happens in the **BOD**y tissues â€” brings $O_2$ to the **Body**.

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
