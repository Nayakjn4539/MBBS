---
status: pending
tags: []
subject: Physiology
topic: Transport Of Gases In Blood
up: 549
---
# Carbon Dioxide Transport in Blood

[[Carbon Dioxide Transport in Blood|Carbon dioxide]] ($CO_2$) is a major end-product of aerobic cellular metabolism. It is continuously produced by the tissues and must be transported via the venous blood to the [[Anantomical development of lungs\|lungs]] for expiration. Under normal resting conditions, approximately **4 mL of $CO_2$** is transported from the tissues to the lungs in each 100 mL of blood.

The transport of carbon dioxide occurs through three primary mechanisms in the blood:

### 1. Transport in the Dissolved State (7%)
Because $CO_2$ is highly soluble in water (much more so than oxygen), a small portion simply dissolves directly in the [[Blood|blood plasma]] and intracellular fluid of the red blood cells. 
*   **Mechanism:** $CO_2$ dissolves in the fluid compartment according to its partial pressure ($PCO_2$).
*   **Contribution:** This accounts for roughly **7%** of the total $CO_2$ transported.

### 2. Transport as Carbamino Compounds (23%)
$CO_2$ can react directly with amine radicals ($-NH_2$) of various blood proteins to form **carbamino compounds**. 
*   **Mechanism:** Most of this $CO_2$ binds specifically to the globin chains of [[hemoglobin]] inside the [[Red Cells|erythrocytes]], forming **carbaminohemoglobin** ($HbCO_2$). A much smaller fraction binds to [[plasma proteins]].
*   **Characteristics:** This reaction is rapid and reversible, allowing $CO_2$ to easily unbind when the blood reaches the pulmonary capillaries.
*   **Contribution:** This mechanism accounts for about **23%** of the total $CO_2$ transported.

### 3. Transport as Bicarbonate Ions (70%)
The vast majority of $CO_2$ is transported in the blood in the form of **bicarbonate ions** ($HCO_3^-$). This process relies heavily on a specialized enzyme located exclusively inside the red blood cells.

*   **Step 1:** Dissolved $CO_2$ diffuses from the tissue plasma into the red blood cells.
*   **Step 2:** Inside the cell, $CO_2$ rapidly reacts with water ($H_2O$) to form **carbonic acid** ($H_2CO_3$). This reaction is catalyzed by the enzyme **carbonic anhydrase**, which accelerates the process thousands of times.
*   **Step 3:** Carbonic acid is highly unstable and rapidly dissociates into a **hydrogen ion** ($H^+$) and a **bicarbonate ion** ($HCO_3^-$).
*   **Step 4:** The highly accumulating $HCO_3^-$ diffuses out of the red blood cell into the blood plasma, where it travels to the lungs. 

### Table: Summary of CO2 Transport Methods

| Form of Transport | Percentage of Total $CO_2$ | Primary Location / Mechanism |
| :--- | :---: | :--- |
| **Bicarbonate Ions** | 70% | Formed inside red blood cells via carbonic anhydrase, transported in plasma |
| **Carbaminohemoglobin** | 23% | Bound directly to terminal amine groups of hemoglobin |
| **Dissolved CO2** | 7% | Dissolved freely in blood plasma and cellular fluid |

---

### The Chloride Shift (Hamburger Phenomenon)
As massive amounts of negatively charged bicarbonate ions ($HCO_3^-$) diffuse out of the red blood cells into the plasma, the inside of the cell would theoretically become overly positive. 
*   To maintain electrical neutrality, negatively charged **chloride ions** ($Cl^-$) diffuse *into* the red blood cell from the plasma.
*   This rapid exchange is mediated by a specific transport protein known as **Anion Exchanger 1** (also called **Band 3 protein**).
*   This phenomenon is called the **[[chloride shift]]** or the **Hamburger phenomenon**. 
*   Because $Cl^-$ entering the cell is osmotically active, it brings water with it, causing venous red blood cells to swell slightly (increasing the venous hematocrit compared to arterial blood).

> [!warning] Diagram Alert
> flowchart showing CO2 diffusing from tissues into a red blood cell, undergoing conversion to bicarbonate via carbonic anhydrase, and exchanging with chloride across the red blood cell membrane

### The Haldane Effect
The **[[Haldane effect]]** dictates that the binding of oxygen to hemoglobin reduces hemoglobin's affinity for $CO_2$. This plays a pivotal role in promoting $CO_2$ transport and exchange:
1.  **In the Lungs:** As oxygen loads onto hemoglobin, it causes hemoglobin to become a stronger acid. This has two effects:
    *   It directly displaces $CO_2$ from the carbaminohemoglobin complex.
    *   It causes hemoglobin to release $H^+$ ions, which then bind with $HCO_3^-$ to form carbonic acid, which rapidly dissociates into $H_2O$ and $CO_2$ for expiration.
2.  **In the Tissues:** As oxygen is unloaded, deoxyhemoglobin acts as an excellent buffer. It binds $H^+$ efficiently, allowing more $CO_2$ to be converted into bicarbonate and facilitating the loading of $CO_2$ from the tissues into the blood.

### The CO2 Dissociation Curve
*   The relationship between blood $PCO_2$ and total $CO_2$ content is depicted by the **CO2 dissociation curve**. 
*   Unlike the sigmoidal oxygen dissociation curve, the $CO_2$ curve is nearly a straight line (rectangular hyperbola) within the physiological range of $PCO_2$ (40 mmHg to 45 mmHg).
*   Normal venous blood contains about **52 mL $CO_2$ per 100 mL** of blood ($PCO_2$ = 45 mmHg).
*   Normal arterial blood contains about **48 mL $CO_2$ per 100 mL** of blood ($PCO_2$ = 40 mmHg). 

---

**Mnemonic to Remember $CO_2$ Transport Methods:**
Just remember **B.C.D.** for how Carbon Dioxide moves around!
*   **B** - **B**icarbonate (70%, the biggest chunk!)
*   **C** - **C**arbaminohemoglobin (23%)
*   **D** - **D**issolved (7%)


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
