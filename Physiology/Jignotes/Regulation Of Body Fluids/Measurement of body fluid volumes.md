---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 288
---

# Measurement of body fluid volumes

### **Basic Principle of Measurement**

The measurement of various [[body fluid compartments]] is based on the **[[indicator dilution principle]]** (also known as the dye dilution method). 

The fundamental concept involves injecting a known mass (or volume and concentration) of a specific indicator substance into a fluid compartment, allowing it to distribute and mix evenly, and then measuring its final concentration.

**Formula for Indicator Dilution Principle:**
$Volume = \frac{Mass \text{ of indicator injected}}{Concentration \text{ of indicator in the compartment}}$

If a portion of the indicator is excreted or metabolized before complete mixing occurs, the formula is modified to:
$Volume = \frac{Mass \text{ injected} - Mass \text{ excreted/metabolized}}{Final \text{ Concentration}}$

> [!warning] Diagram Alert
> Schematic representation of the indicator-dilution principle showing injection of a known mass of indicator into a fluid compartment and subsequent measurement of its concentration to calculate the total volume

---

### **Characteristics of an Ideal Indicator**

For an indicator substance to accurately measure a specific body fluid volume, it must possess the following properties:
*   It must **distribute exclusively and evenly** in the specific fluid compartment being measured.
*   It must be **nontoxic** and physiologically inert.
*   It must **not alter the volume or distribution** of the body fluid itself (e.g., it must not act as a potent [[osmotic diuretic]]).
*   It must **not be rapidly metabolized or excreted** before uniform distribution occurs (if excreted, the exact amount must be easily quantifiable).
*   It must be **easy to measure** accurately.
*   It must **not change the color** of the body fluids permanently.

---

### **Specific Indicators for Body Fluid Compartments**

| Fluid Compartment | Commonly Used Indicators |
| :--- | :--- |
| **[[Total Body Water]] (TBW)** | Deuterium oxide ($D_2O$), Tritium oxide ($T_2O$), Aminopyrine, Antipyrine |
| **[[Extracellular Fluid]] (ECF)** | Inulin, [[Sucrose]], [[Mannitol]], Radioactive sodium ($^{24}Na$), Radioactive chloride ($^{36}Cl$), Thiosulfate |
| **Plasma Volume (PV)** | Evans blue dye (T-1824), Radioiodinated serum albumin (RISA or $^{125}I$-albumin) |
| **Red Cell Volume / Blood Volume** | Chromium-tagged red blood cells ($^{51}Cr$), Radioactive iron ($^{59}Fe$), Radioactive phosphorus ($^{32}P$) |

> **Mnemonic for Fluid Indicators:** 
> * **T**otal Body Water: **D**rink **T**ea **A**lways (Deuterium, Tritium, Aminopyrine)
> * **E**xtracellular Fluid: **I**n **S**ome **M**en (Inulin, Sucrose, Mannitol)
> * **P**lasma: **E**xtra **A**lbumin (Evans blue, [[Albumin]]/RISA)

---

### **Directly Measured Compartments**

#### **1. Measurement of Total Body Water (TBW)**
*   **Principle:** The indicator must easily cross both the capillary membrane and the [[cell membrane]] to distribute evenly across all intracellular and extracellular spaces.
*   **Indicators:** Tritium oxide (radioactive water) and Deuterium oxide (heavy water) are most ideal because they behave exactly like body water. Aminopyrine is an organic compound that also rapidly distributes throughout total body water.

#### **2. Measurement of Extracellular Fluid (ECF) Volume**
*   **Principle:** The indicator must readily cross the capillary wall but must *not* cross the cell membrane to enter the [[Chemical acid-base buffer systems|intracellular fluid]].
*   **Indicators:** Large sugar molecules like **Inulin**, **Sucrose**, and **Mannitol** are commonly used because they distribute rapidly in the ECF but do not penetrate cells. Radioactive ions like $^{24}Na$ and $^{36}Cl$ are also used, though they may slightly enter cells, giving a marginally overestimated volume (often called the sodium space).

#### **3. Measurement of Plasma Volume (PV)**
*   **Principle:** The indicator must remain entirely within the vascular compartment and must not cross the capillary endothelium. 
*   **Indicators:** Substances that strongly bind to [[plasma proteins]] are utilized. **Evans blue dye** (T-1824) tightly binds to albumin. Alternatively, albumin directly tagged with radioactive iodine (**Radioiodinated serum albumin**) can be injected.

#### **4. Measurement of Blood Volume (BV)**
*   **Direct Method:** A known amount of the patient’s own red blood cells is tagged with a radioactive isotope, most commonly **$^{51}Cr$** (Chromium-tagged red blood cells), and reinjected. After mixing, the dilution of the radioactive cells is measured. 
*   **Indirect Method (Calculated):** If the Plasma Volume and the [[Dengue Syndrome|Hematocrit]] (Packed Cell Volume or PCV) are known, Total Blood Volume can be calculated mathematically:
    *   $BV = \frac{Plasma Volume}{1 - Hematocrit}$
    *   *Example:* If PV is 3 L and Hematocrit is 0.40 (40%), $BV = \frac{3}{1 - 0.40} = 5 L$.

---

### **Indirectly Measured Compartments (Calculated Volumes)**

Certain [[Composition of Body Fluids#Fluid Compartments|fluid compartments]] cannot be measured directly because there are no known indicators that distribute *exclusively* within them. They are derived mathematically by subtracting one directly measured compartment from another.

#### **1. Measurement of Intracellular Fluid (ICF) Volume**
*   No indicator can exclusively enter and remain in the ICF without first passing through and partially remaining in the ECF.
*   **Calculation:** Measured by subtracting ECF volume from TBW.
    *   $ICF Volume = TBW - ECF Volume$

#### **2. Measurement of Interstitial Fluid (ISF) Volume**
*   No indicator distributes exclusively in the interstitial space without also remaining in the blood plasma.
*   **Calculation:** Measured by subtracting Plasma Volume from the ECF volume.
    *   $ISF Volume = ECF Volume - Plasma Volume$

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
