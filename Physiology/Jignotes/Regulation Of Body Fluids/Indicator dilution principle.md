---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Body Fluids
up: 289
---

### Indicator Dilution Principle

**Definition and Core Concept**
The indicator dilution principle is a fundamental method used in physiology to measure the volume of various [[body fluid compartments]]. It is based on the conservation of mass, demonstrating that if a known amount (mass) of a specific indicator is dispersed evenly in an unknown fluid compartment, the final concentration can be used to determine the total volume of that compartment.

**The Formula**
The principle relies on a simple equation indicating that the total mass of the substance injected equals the total mass of the substance dispersed in the compartment:
**Mass = Volume × Concentration**

*   **Mass Injected ($M$)**: The known quantity of the indicator administered ($Volume_A \times Concentration_A$).
*   **Final Concentration ($C$)**: The concentration of the indicator in the sample taken after complete mixing ($Concentration_B$).
*   **Unknown Volume ($V$)**: The volume of the body fluid compartment being measured ($Volume_B$).

Calculated as:
**$Volume_B = \frac{Mass\ Injected}{Final\ Concentration_B}$**

*(Note: If any of the indicator leaks out of the compartment, is excreted, or is metabolized before complete mixing, that amount must be subtracted from the injected mass to ensure accuracy).*

> [!warning] Diagram Alert
> flowchart showing the injection of a known mass of dye from a syringe into a fluid chamber, the mixing process, and the extraction of a sample for concentration analysis to calculate the total volume

### Characteristics of an Ideal Indicator
To yield accurate measurements, an indicator must possess specific physiological and chemical properties:
*   **Confined to the compartment:** It must not leak out of the specific fluid compartment being measured.
*   **Even distribution:** It must disperse and mix evenly and uniformly throughout the entire compartment.
*   **Metabolically stable:** It should not be synthesized, metabolized, or excreted by the body before uniform mixing is achieved.
*   **Non-toxic:** It must be safe for human administration.
*   **Physiologically inert:** It must not alter the target volume, meaning it lacks severe osmotic effects that would cause water to shift between compartments.
*   **Easily measurable:** Its concentration must be easy to analyze precisely in a fluid sample.

> **Mnemonic for Ideal Indicator Properties: M-E-D-I-C**
> *   **M**easurable easily and accurately
> *   **E**venly distributes
> *   **D**oes not alter fluid volume (non-toxic/physiologically inert)
> *   **I**ntact (not rapidly metabolized or excreted)
> *   **C**onfined to the target compartment

### Indicators Used for Specific Body Fluid Compartments

Different compartments require specific markers based on their anatomical and physiological barriers.

| Compartment | Choice of Indicator |
| :--- | :--- |
| **[[Total Body Water]] (TBW)** | Deuterium, Tritium, Antipyrine |
| **[[Extracellular Fluid]] (ECF)** | Inulin, [[Sucrose]], [[Mannitol]] |
| **Plasma Volume (PV)** | [[Albumin]], Evans Blue dye |
| **Blood Volume** | Chromium tagged RBCs |

### Indirect Measurement of Compartments (Derived Volumes)
Some body fluid compartments cannot be measured directly because no known indicator restricts itself perfectly to their boundaries without entering others. Their volumes must be calculated indirectly using values obtained from directly measured compartments.

1.  **Intracellular Fluid (ICF) Volume**
    *   Formula: **ICF = Total Body Water - Extracellular Fluid**
2.  **Interstitial Fluid (ISF) Volume**
    *   Formula: **ISF = Extracellular Fluid - Plasma Volume**
3.  **Total Blood Volume**
    *   Formula: **Total Blood Volume = $\frac{Plasma Volume}{1 - Hematocrit}$**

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
