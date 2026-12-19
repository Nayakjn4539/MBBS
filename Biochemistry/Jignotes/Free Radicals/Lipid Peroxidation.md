---
status: pending
tags: []
subject: Biochemistry
topic: Free Radicals
up: 654
---

# Lipid Peroxidation

### Overview of Lipid Peroxidation

Lipid peroxidation is the free radical-induced oxidative degradation of [[Lipid Chemistry|polyunsaturated fatty acids]] (PUFA) present in cellular and organelle membranes and plasma lipoproteins. Because polyunsaturated fatty acids possess multiple double bonds, their methylene groups are highly susceptible to hydrogen abstraction by [[reactive oxygen species]] (ROS), specifically the hydroxyl radical (OH•). 

This process leads to the loss of membrane fluidity, compromised structural integrity, and generation of highly reactive toxic byproducts.

---

### Phases of Lipid Peroxidation

Lipid peroxidation functions as a continuous, self-propagating chain reaction, often termed the "death kiss" for cells. It occurs in three distinct phases:

**Mnemonic to remember the phases:** **I** **P**eroxidate **T**hings!
*   **I**nitiation
*   **P**ropagation
*   **T**ermination

#### 1. Initiation Phase
*   The primary event is the abstraction of a hydrogen atom from a polyunsaturated fatty acid (LH) by a highly reactive free radical, such as the hydroxyl radical (OH•).
*   This forms a carbon-centered lipid radical (L•) and a molecule of water.
*   **Reaction:** `LH + OH• → L• + H2O`

#### 2. Propagation Phase
*   Under aerobic conditions, the highly unstable lipid radical (L•) rapidly reacts with molecular oxygen (O2) to form a lipid peroxyl radical (LOO•).
*   The lipid peroxyl radical can then abstract a hydrogen atom from *another* adjacent PUFA molecule, forming a lipid hydroperoxide (LOOH) and a new lipid radical (L•).
*   **Reactions:** 
    *   `L• + O2 → LOO•`
    *   `LOO• + LH → LOOH + L•`
*   This sets off a chain reaction. Lipid hydroperoxides can further decompose in the presence of transition metals (like Fe or Cu) to form alkoxy radicals (LO•) and more peroxyl radicals, amplifying the damage.

#### 3. Termination Phase
*   The chain reaction proceeds unchecked until the available PUFA substrate is depleted or until two radicals react with each other to form stable, non-radical, inactive cross-linked products.
*   **Reactions:**
    *   `LOO• + LOO• → LO--OL + O2`
    *   `L• + L• → L--L`
    *   `LOO• + L• → LO--OL`

> [!warning] Diagram Alert
> Flowchart showing the three stages of lipid peroxidation (Initiation, Propagation, Termination) featuring the abstraction of hydrogen from a PUFA and the cyclical propagation chain reaction

---

### Biochemical Markers of Lipid Peroxidation

The breakdown of lipid hydroperoxides yields several unstable degradation products (carbonyls, alkanes, alkenes) that serve as diagnostic markers for [[oxidative stress]].

*   **Malondialdehyde (MDA):** A 3-carbon dialdehyde degradation product (-CHO-CH2-CHO-) that is the most extensively studied biochemical marker of lipid peroxidation.
*   **Thiobarbituric Acid Reactive Substances (TBARS) Assay:** A colorimetric lab test used to estimate total body radical burden. MDA reacts with thiobarbituric acid to produce a red-fluorescent adduct.
*   **Exhaled Volatile Gases:** Peroxidation of ω-6 PUFAs leads to the formation of **pentane**, and peroxidation of ω-3 PUFAs leads to **ethane**, both of which can be clinically measured in exhaled breath.

---

### Pathological Consequences

*   **Membrane Damage (Membranopathy):** Destruction of membrane architecture increases membrane permeability. This leads to an influx of extracellular ions (e.g., Ca2+), causing cellular swelling, mitochondrial damage, and triggering [[apoptosis]].
*   **Lipofuscin Accumulation:** A mixture of cross-linked lipids and proteins (peroxidation products) that accumulates in aging cells (e.g., neurons, cardiac muscle). Macroscopically visible as brown "age spots".
*   **[[Atherosclerosis]] and Coronary Heart Disease:** Free radical damage to PUFAs within [[low-density lipoproteins]] forms oxidized LDL. These are engulfed by macrophages to form foam cells, initiating the formation of atherosclerotic plaques.

---

### Antioxidant Defense Mechanisms 

Aerobic cells possess defense mechanisms to mitigate lipid peroxidation by utilizing [[antioxidants]], which function as free radical scavengers. They are classified based on their mechanism of intervention:

| Class of Antioxidant | Mechanism of Action | Key Examples |
| :--- | :--- | :--- |
| **Preventive Antioxidants** | Intervene at the Initiation phase. Block the initial production of free radicals or remove initiating transition metals. | • [[Catalase]]<br>• Glutathione peroxidase<br>• Endogenous Caeruloplasmin<br>• Metal chelators (EDTA, DTPA) |
| **Chain-Breaking Antioxidants** | Intervene at the Propagation phase. Intercept and quench peroxyl radicals to halt the chain reaction. | • [[Superoxide dismutase]] (SOD)<br>• [[Vitamin E]] (Alpha-tocopherol)<br>• [[Uric Acid Synthesis Inhibitors\|Uric acid]]<br>• Phenols |

**Action of Vitamin E:** 
Alpha-tocopherol (T-OH) is lipid-soluble and resides in the cell membrane to protect against lipid peroxidation. It intercepts the lipid peroxyl radical (ROO•) and donates a hydrogen atom to form a stable, non-propagating tocoperoxyl radical (TO•).
*Reaction:* `T-OH + ROO• → TO• + ROOH`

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
