---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 46
---

# Methods for measurement of bacterial growth

### Measurement of Bacterial Growth

The measurement of **bacterial growth** is essential in clinical and research laboratories to determine the concentration of bacteria in a given sample, assess the phase of the **[[Phases of bacterial growth curve#Bacterial Growth Curve|bacterial growth curve]]**, and conduct **antimicrobial susceptibility testing**. Bacterial growth can be quantified by measuring either the cell concentration or the total biomass.

There are two primary categories of counting bacteria:
1.  **Total Count (TC):** Measures the total number of bacteria, including both live and dead cells in a specimen.
2.  **Viable Count (VC):** Measures only the number of living, metabolically active bacteria capable of multiplication.

| Feature | Total Count | Viable Count |
| :--- | :--- | :--- |
| **Definition** | Counts both living and dead bacteria | Counts only living, multiplying bacteria |
| **Methods** | Direct microscopy, Turbidity | Pour plate method, Miles and Misra method |
| **Time Required** | Rapid / Immediate | Slower (requires incubation time for colonies to grow) |
| **Clinical Utility** | Rapid estimation of bio-burden | Diagnosis of urinary tract infection, assessing bactericidal drug efficacy |

---

### Key Methods for Measuring Bacterial Growth

To remember the four major methods used to measure bacterial growth, use the following mnemonic:
> **Mnemonic:** **"Two Very Big Tubes"**
> *   **T**otal Cell Count
> *   **V**iable Cell Count
> *   **B**iomass Density
> *   **T**urbidity

#### 1. Viable Cell Count
This is the most significant method for determining the concentration of living bacteria in a sample (e.g., for microbial genetics or testing the inactivation of microbes). 

*   **Principle:** A sample is serially diluted (usually 10-fold), and an exact aliquot (e.g., 0.1-mL) is plated on a suitable **nutrient agar** medium. After incubation, each single viable bacterium or clump of bacteria multiplies to form a visible, distinct colony. 
*   **Unit of Measurement:** The result is expressed as **Colony Forming Units (CFU)/mL**.
*   **Statistical Accuracy:** For the most accurate data, plates containing between 30 and 300 colonies are chosen for counting.
*   **Calculation:** $\text{Plate count} \times \text{Dilution factor} \times 10 = \text{CFU/mL}$.
*   **Major Techniques:**
    *   **Pour Plate Method**: Used primarily for precise quantification. A specific volume of the specimen is pipetted onto a sterile petri dish, then warm liquid **sterile agar medium** is poured over it. The plate is swirled to mix and allowed to set before incubation.
    *   **Surface Viable Count** (e.g., **Miles and Misra method**): Used routinely in clinical microbiology to quantify bacteria in urine samples to determine **significant bacteriuria**.

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of serial dilution and the Pour Plate technique showing isolated colonies growing on and within the agar

#### 2. Turbidity (Optical Density)
**Turbidity** is a rapid, indirect method that measures the cloudiness of a liquid bacterial culture.
*   **Principle:** As bacteria multiply in a liquid medium, they scatter light. A **spectrophotometer** (or photoelectric means) is used to measure the amount of unscattered light that passes through the sample. 
*   **Characteristics:** The turbidity is directly proportional to the total cell mass (both live and dead bacteria). To find the viable cell count from turbidity, the investigator must correlate the optical density readings with a standard calibration curve of known viable counts.

#### 3. Biomass Density
Measuring the total cellular mass is critical for biochemical and nutritional studies of bacteria.
*   **Direct Measurement:** The culture is washed with distilled water, and the **dry weight** of the microbial mass is determined. Although highly accurate, this process is very cumbersome.
*   **Indirect Measurement:** The biomass can be estimated by measuring a major cellular component, such as **bacterial protein concentration**, or by centrifuging the culture and determining the volume of the packed cells (**packed cell volume**).

#### 4. Total Cell Count (Direct Microscopic Count)
This method determines the absolute number of cells in a sample but cannot distinguish between living and dead bacteria.
*   **Microscopic Counting:** A known volume of the bacterial suspension is placed on a specially ruled glass slide (e.g., a **hemocytometer** or counting chamber) and the cells are counted directly under a light microscope. 
*   **Electronic Cell Counters:** Automated devices can rapidly count the number of particles (bacteria) suspended in a conductive fluid as they pass through a tiny orifice.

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
