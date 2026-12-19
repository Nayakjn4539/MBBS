---
status: pending
tags: []
subject: Physiology
topic: Hormone Physiology
up: 817
---

# Enzyme-Linked Immunosorbent Assay

### **Enzyme-Linked Immunosorbent Assay (ELISA)**

**Definition and Purpose**
The Enzyme-Linked Immunosorbent Assay (commonly known as [[Enzyme-Linked Immunosorbent Assay\|ELISA]]) is a highly sensitive and specific laboratory technique used to measure the concentration of almost any protein, including various Functional Organization Of The Human Body And Control Of Internal Environment. It effectively combines the high specificity of [[antibodies]] with the extreme sensitivity of simple enzyme assays.

**Basic Principles**
Unlike competitive binding assays such as [[radioimmunoassay]] (RIA), ELISA utilizes *excess antibodies* to ensure that all target hormones present in the sample are captured into antibody-hormone complexes. The amount of the hormone present in the test sample or standard is **directly proportional** to the amount of product formed at the end of the assay. 

> [!warning] Diagram Alert
> step by step flowchart showing the basic principles of the enzyme linked immunosorbent assay detailing the sequential addition of primary antibody secondary antibody enzyme linked tertiary antibody and substrate

**Step-by-Step Procedure**
The assay is typically performed as a solid-phase assay on plastic plates containing 96 small wells. The sequence of events is as follows:
1. **Coating:** Each well is coated with a primary antibody (**AB1**) that is highly specific for the Functional Organization Of The Human Body And Control Of Internal Environment being assayed. 
2. **Sample Addition:** The patient samples or known standards are added to the wells. The hormone binds to AB1.
3. **Secondary Antibody:** A second antibody (**AB2**) is added. This antibody is also specific for the target hormone but binds to a distinctly different site on the hormone molecule.
4. **Tertiary Antibody & Enzyme:** A third antibody (**AB3**) is introduced, which specifically recognizes and binds to AB2. AB3 is uniquely coupled to an [[Enzyme|enzyme]].
5. **Substrate Addition:** A suitable substrate is added to the wells. 
6. **Detection:** The enzyme acts on the substrate to convert it into a product. This product is easily detected and quantified using colorimetric or fluorescent optical methods.

*Note on Amplification:* Because each individual enzyme molecule catalyzes the formation of many thousands of product molecules, the signal is massively amplified. This allows for the detection of even minuscule amounts of hormone molecules.

**Comparison: ELISA vs. Radioimmunoassay (RIA)**

| Feature | Enzyme-Linked Immunosorbent Assay (ELISA) | Radioimmunoassay (RIA) |
| :--- | :--- | :--- |
| **Binding Mechanism** | Uses excess antibodies to capture all hormone molecules | Uses competitive binding principles |
| **Detection Method** | Enzyme converts a substrate into a colorimetric/fluorescent product | Uses radioactively labeled hormones |
| **Environmental Hazard** | Very low (produces no radioactive waste) | High (utilizes radioactive isotopes) |
| **Signal Strength** | Proportional to the amount of product formed | Inversely related to bound radioactive hormone |

**Advantages and Clinical Significance**
ELISA has become the standard in modern clinical and research laboratories for assessing hormone levels due to several distinct advantages:
* **Safety:** It does not use radioactive isotopes, completely eliminating radioactive waste and environmental hazards.
* **High Throughput:** Because it is a solid-phase assay performed on 96-well plates, much of the process can be fully automated.
* **Accuracy and Cost:** It is a highly cost-effective and accurate method for clinical diagnostics.

> **Mnemonic for ELISA steps:**
> **C**ats **S**ee **S**ome **T**iny **S**piders **D**ancing
> **C**oating (AB1) $\rightarrow$ **S**ample $\rightarrow$ **S**econdary antibody (AB2) $\rightarrow$ **T**ertiary antibody with enzyme (AB3) $\rightarrow$ **S**ubstrate $\rightarrow$ **D**etection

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
