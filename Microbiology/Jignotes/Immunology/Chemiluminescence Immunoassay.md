---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 361
---

# Chemiluminescence Immunoassay

### Chemiluminescence Immunoassay (CLIA)

**Definition**
A chemiluminescence immunoassay (CLIA) is an advanced, newer immunoassay technique used for the detection of antigens or [[Antibody]] in a clinical sample. It utilizes chemiluminescent compounds as detector molecules instead of traditional enzymes, fluorescent dyes, or radioactive isotopes.

**Principle**
*   **Chemiluminescence** refers to a chemical reaction in which energy is generated and emitted in the form of light.
*   In this assay, specific Antibody or antigens are labeled with chemiluminescent compounds.
*   When the labeled molecule binds to its target during an antigen-antibody reaction, a chemical reaction is triggered that emits light.
*   The emitted light serves as the signal for the reaction. 
*   The intensity of the emitted light can be measured, and the concentration of the target analyte in the sample can be accurately calculated based on this measurement.

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of antigen-antibody binding with a chemiluminescent label, addition of a trigger, and subsequent light emission detected by a luminometer

**Detection and Measurement**
*   **Label:** Chemiluminescent compounds.
*   **Detector:** The emitted light is detected and quantified using a highly sensitive instrument called a **luminometer**.

**Key Features and Advantages**
*   **High Sensitivity:** It is extremely sensitive, often surpassing traditional conventional techniques like [[Enzyme-linked immunosorbent assay]] (ELISA).
*   **Automation:** The method is fully automated, making it highly efficient for processing a large volume of samples in diagnostic laboratories.
*   **Safety:** It provides a safe alternative to [[Radioimmunoassay]] (RIA) by eliminating the hazards associated with radioactive isotopes.

**Clinical Applications**
*   **Routine Diagnostics:** Widely used for the qualitative and quantitative detection of various microbial antigens, serum antibodies, hormones, proteins, and drugs.
*   **Drug Susceptibility Testing:** The property of chemiluminescence has also been innovatively applied for the drug sensitivity testing of ***[[Mycobacterium tuberculosis]]***.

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
