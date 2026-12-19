---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 287
---

### Body Fluid Compartments

About 60% of the total body weight in a normal young adult male is composed of water, referred to as [[Total Body Water]] (TBW). For a standard 70 kg adult, this roughly equals 42 liters of fluid. The TBW is unevenly distributed across several intercommunicating compartments.

#### Subdivisions of Fluid Compartments

Total Body Water is distributed into two major functional divisions:

1. **Intracellular Fluid (ICF)** 
   - Refers to the fluid contained inside the cells. 
   - Constitutes **2/3rd of TBW** (approximately 40% of total body weight, or ~28 liters in a 70 kg adult).

2. **[[Extracellular Fluid]] (ECF)** 
   - The fluid present outside the cells, which constitutes the **internal environment** (also known as the *milieu intérieur*) of the body. 
   - Constitutes **1/3rd of TBW** (approximately 20% of total body weight, or ~14 liters).
   - The Extracellular Fluid is further subdivided into:
     - **Interstitial Fluid**: The fluid that percolates in the tissue spaces between the cells. It comprises about **3/4th of the ECF** (roughly 15% of body weight).
     - **[[Plasma]]**: The fluid component of blood flowing within the vascular system. It comprises about **1/4th of the ECF** (roughly 5% of body weight).
     - **Transcellular Fluid**: A minor sub-compartment of ECF that includes specialized fluids such as cerebrospinal, synovial, peritoneal, pericardial, and intraocular fluids.

> [!warning] Diagram Alert
> Flowchart illustrating Total Body Water distribution into Intracellular Fluid and Extracellular Fluid (Plasma and Interstitial fluid) along with their respective percentages.

---

### Ionic Composition of Body Fluids

While the total sum of cations equals the total sum of anions in each fluid compartment (making the fluids electrically neutral), the specific distribution of electrolytes is strikingly different between the Intracellular Fluid and the Extracellular Fluid.

- **Extracellular Fluid Profile**: 
  - **Dominant Cation**: [[Sodium]] (Na+)
  - **Dominant Anions**: Chloride (Cl-), [[Bicarbonate Buffer|Bicarbonate]] (HCO3-)
- **Intracellular Fluid Profile**: 
  - **Dominant Cations**: [[Potassium]] (K+), [[Magnesium]] (Mg++)
  - **Dominant Anions**: Phosphates (PO4 3-), Protein anions

#### Table: Concentration of Major Ions in ECF and ICF
| Ions | Extracellular Fluid (mmol/L of H2O) | Intracellular Fluid (mmol/L of H2O) |
|---|---|---|
| **Sodium (Na+)** | 145 | 12 |
| **Potassium (K+)** | 5 | 140 |
| **[[Calcium]] (Ca++)** (ionized) | 1.2 | 0.1 µmol/L |
| **Magnesium (Mg++)** | 1.5 | 20 |
| **Chloride (Cl-)** | 110 | 5 |
| **Bicarbonate (HCO3-)** | 27 | 10 |
| **Phosphates (PO4 3-)** | 2 | 60 |
*Data derived from the composition of plasma and cellular fluids.*

---

### Measurement of Body Fluid Volumes

Body fluid volumes are calculated using the **[[Indicator Dilution Principle]]**. A known amount of an indicator is injected, allowed to distribute uniformly, and its concentration in the compartment is measured to determine the final volume. 

*Characteristics of an ideal indicator*: It must distribute only in the compartment being measured, it must not be toxic, it should not be rapidly metabolized or excreted, and it should not alter water distribution.

#### Direct Measurement Indicators:
| Fluid Compartment | Indicators Used |
|---|---|
| **Total Body Water (TBW)** | Deuterium oxide, Tritium oxide, Aminopyrine |
| **Extracellular Fluid (ECF)** | Inulin, [[Sucrose]], [[Mannitol]] |
| **Plasma Volume (PV)** | Evans Blue dye, Radiolabeled Albumin |
| **Blood Volume (BV)** | Chromium tagged RBCs |

*Mnemonic to remember volume indicators:*
**T**iny **E**lephants **P**lay **B**aseball
- **T**BW = Tritium / Deuterium
- **E**CF = Extracellular sugars (Inulin, Sucrose, Mannitol)
- **P**lasma = Plasma proteins (Albumin) / Evans Blue
- **B**lood = Blood cells (Tagged RBCs)

#### Indirect Calculations:
Certain compartments cannot be measured directly because there is no indicator that selectively confines itself to them without entering others. These are determined by subtraction:
- **Interstitial Fluid Volume** = Extracellular Fluid - Plasma Volume
- **Intracellular Fluid Volume** = Total Body Water - Extracellular Fluid
- **Blood Volume** can also be derived mathematically from plasma volume: `Blood Volume = Plasma Volume / (1 - Hematocrit)`.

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
