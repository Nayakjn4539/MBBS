---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 186
---

# Continuous Cell Lines

### Continuous Cell Lines in Viral Diagnosis

Continuous cell lines are populations of cells derived from malignant tumors or immortalized tissues that possess the ability to be serially subcultured indefinitely in vitro. In modern diagnostic microbiology, cultivating viruses in tissue culture flasks utilizing these cell lines is the most practical and widely used method for viral isolation, having largely replaced obsolete methods such as [[animal inoculation]] and explant culture.

#### Preparation and Maintenance
*   **Tissue Digestion:** Tissues are digested with proteolytic enzymes, such as [[trypsin]] or collagenase, to dissociate the tissue into individual cells.
*   **Suspension:** Cells are suspended in a specialized viral growth medium. This medium contains a balanced salt solution, essential amino acids, vitamins, glucose, and is supplemented with 5–10% fetal calf serum and antibiotics.
*   **pH Regulation:** A buffer (like bicarbonate) maintains a pH of 7.2–7.4, and phenol red is used as a pH indicator.
*   **Incubation:** The cells adhere to the flat surface of the tissue culture flasks and divide to form a confluent monolayer sheet within a week.

#### Common Continuous Cell Lines and Their Applications
Different viruses exhibit distinct tropisms and require specific cell lines for optimal growth and isolation.

| Continuous Cell Line | Source / Origin | Target Viruses / Pathogens |
| :--- | :--- | :--- |
| **HeLa cell line** | Human cervical carcinoma | Adenoviruses, [[Poliovirus]], [[Chlamydia trachomatis]] |
| **Vero cell line** | Vervet monkey kidney | [[Rabies virus]], [[Measles virus]] (using Vero/hSLAM cell line) |
| **HEp-2 cell line** | Human epithelioma | Adenoviruses, [[Respiratory syncytial virus]] |
| **BHK cell line** | Baby hamster kidney | Rabies virus |
| **A549 cell line** | Human lung carcinoma | Adenoviruses |
| **KB cell line** | Human oral epidermoid carcinoma| Adenoviruses |
| **McCoy cell line** | Mouse fibroblasts | Chlamydia trachomatis |

*(Note: Although Chlamydia trachomatis is an obligate intracellular bacterium and not a virus, its cultivation relies entirely on viral cell line techniques like McCoy and HeLa cells).*

#### Detection of Viral Growth in Cell Lines
Since viruses are too small to be seen under a standard light microscope, their replication within continuous cell lines is confirmed using several indirect detection methods:

**1. Cytopathic Effect (CPE)**
CPE refers to the characteristic morphological changes or degeneration of host cells induced by viral replication. 
*   **Rapid crenation and total degeneration:** Characteristic of [[Enteroviruses]] (e.g., Poliovirus).
*   **Syncytium (Multinucleated giant cell) formation:** Fusion of infected cells seen in Measles virus (producing Warthin-Finkeldey cells), Respiratory syncytial virus, and [[Herpes simplex virus]].
*   **Diffuse rounding and ballooning:** Seen in Herpes simplex virus and [[Varicella-zoster virus]].
*   **Grape-like clustering:** Swollen cells clumping together, characteristic of Adenoviruses.
*   **Owl's eye appearance:** Very large cells with prominent intranuclear inclusions, characteristic of [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]].

> **Mnemonic for Syncytium-forming viruses:**
> **"My RSV Has Syncytia"**
> **M** = Measles virus
> **RSV** = Respiratory syncytial virus
> **H** = Herpes simplex virus

**2. Shell Vial Technique**
A rapid modification of standard cell culture. The clinical specimen is centrifuged onto the monolayer sheet to force viral entry, significantly speeding up viral replication. Early viral antigens are then detected in 1–2 days using a direct [[immunofluorescence assay]]. This is highly useful for slow-growing viruses like Cytomegalovirus.

**3. Hemadsorption**
Certain viruses express hemagglutinin glycoproteins on the surface of the infected host cells. When guinea pig or human [[Red Cells|erythrocytes]] are added to the culture, they strongly adhere (adsorb) to the infected cells. This confirms the presence of viruses like [[Parainfluenza virus]], [[Mumps virus]], and [[Influenza virus]].

**4. Viral Interference**
Used to detect non-cytopathic viruses (viruses that grow without causing visible CPE). The presence of the primary virus is confirmed by inoculating a secondary, highly cytopathic "challenge" virus into the same culture. If the first virus is present, it *interferes* with and prevents the CPE of the second virus.
*   *Example:* [[Rubella virus]] (non-cytopathic) is confirmed by challenging the culture with a cytopathic Echovirus.

**5. Immunofluorescence Assay (Direct-IF)**
Infected cells are mounted on a slide, stained with virus-specific antibodies tagged with a fluorescent dye, and examined under a [[fluorescent microscope]]. This provides rapid and specific identification of the viral antigens.

> [!warning] Diagram Alert
> Flowchart illustrating the preparation of a continuous cell line from immortalized cells, inoculation with a viral specimen, and the subsequent diagnostic observation paths including CPE, hemadsorption, and the shell vial technique with immunofluorescence.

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
