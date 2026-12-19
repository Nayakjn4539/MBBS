---
status: pending
tags: []
subject: Physiology
topic: Blood And Plasma Proteins
up: 405
---

# Blood Volume Measurement

The normal [[Blood Volume Measurement|blood volume]] in an average adult is 5 to 6 liters, which accounts for approximately 8% of the total [[Obesity|body weight]]. It comprises two main components: the fluid component known as plasma (about 55% of total volume) and the cellular component or formed elements (about 45% of total volume). 

> [!warning] Diagram Alert
> flowchart showing the steps of the indicator dilution principle and calculation of total blood volume

#### **The [[Indicator Dilution Principle]]**
The measurement of body fluid volumes, including blood volume, is based on the **indicator dilution principle**. 

*   **Mechanism:** A known amount (mass) of a specific tracer substance or dye is injected into the bloodstream. 
*   **Equilibration:** The substance is allowed to uniformly mix and distribute throughout the targeted fluid compartment.
*   **Sampling:** A sample of plasma is collected, and the final concentration of the indicator is measured.
*   **Formula:** The volume of distribution is calculated using the formula:
    *   **Volume (V)** = $\frac{\text{Amount of substance injected} - \text{Amount removed/excreted}}{\text{Final concentration per ml}}$.

For an ideal indicator that does not leak out of the compartment, the calculation simplifies to: $V = \frac{Mass}{Concentration}$.

#### **Measurement of Plasma Volume**
To measure the plasma volume, the indicator used must remain completely confined to the vascular compartment and should not cross the capillary wall into the [[Chemical acid-base buffer systems|interstitial fluid]]. 

*   **Indicators Used:** 
    1.  **Evans blue (T-1824):** A dye that tightly binds to [[plasma proteins]].
    2.  **[[Radioactive iodine]] ($^{131}$I):** Used to label [[Albumin|serum albumin]] (radioiodinated serum albumin), which remains within the plasma.
*   **Normal Value:** The average plasma volume is approximately 3.5 Liters, which corresponds to about 5% of the body weight of a 70 kg man.

#### **Measurement of Red Cell Volume**
Red cell volume is the total volume occupied by all circulating [[Red Cells|erythrocytes]]. 

*   **Indicators Used:** Radioactive isotopes are used to tag the patient's own red blood cells.
*   **Common Tags:**
    1.  **Chromium-51 ($^{51}$Cr):** The most commonly used isotope. Red blood cells are incubated in a chromium solution to attach the tag.
    2.  **Iron-59 ($^{59}$Fe)**.
    3.  **Phosphorus-32 ($^{32}$P)**.
*   **Procedure:** A known fraction of tagged red cells is injected into the patient. After proper mixing has occurred in the circulation, a blood sample is drawn, and the fraction of tagged cells is measured to calculate the total red cell volume.

#### **Calculation of Total Blood Volume**
Directly measuring the entire blood volume is difficult, so it is usually calculated indirectly. If either the plasma volume or the red cell volume is known, and the hematocrit (packed cell volume) is determined, the total blood volume can be calculated mathematically.

*   **Formula using Plasma Volume:**
    $$\text{Total Blood Volume} = \frac{\text{Plasma Volume} \times 100}{100 - \text{Hematocrit}}$$
*   **Formula using Red Cell Volume:**
    $$\text{Total Blood Volume} = \frac{\text{Red Cell Volume} \times 100}{\text{Hematocrit}}$$

*(Note: These calculations assume the hematocrit is uniform throughout the vascular system, though minor corrections are sometimes applied in advanced clinical settings to account for differences between peripheral and central hematocrit).*

#### **Summary of Compartments and Indicators**

| Fluid Compartment | Principle Indicators Used | Normal Average Volume |
| :--- | :--- | :--- |
| **Total Blood Volume** | Calculated from Plasma or Red Cell Volume | 5 - 6 Liters (8% body weight) |
| **Plasma Volume** | Evans blue dye, $^{131}$I-serum albumin | 3.5 Liters (5% body weight) |
| **Red Cell Volume** | $^{51}$Cr, $^{59}$Fe, or $^{32}$P tagged red blood cells | ~2.0 - 2.5 Liters |

***

*Mnemonic to remember the indicators:*
**P**lasma uses **P**rotein-binders (**E**vans blue, **I**odine-albumin).
**R**ed cells use **R**adioactive metals (**Cr**homium, **Fe**rrum, **P**hosphorus).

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
