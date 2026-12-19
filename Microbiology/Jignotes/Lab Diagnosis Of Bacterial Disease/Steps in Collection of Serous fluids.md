---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 87
---

### Steps in the Collection of Serous Fluids

Serous fluids represent the clinical specimens collected from normally sterile body cavities. These include [[cerebrospinal fluid]] (CSF), [[pleural fluid]], [[peritoneal fluid]], synovial fluid, and pericardial fluid. Prompt and proper collection is crucial for the [[Alcoholic Ketoacidosis#Laboratory Diagnosis|laboratory diagnosis]] of invasive bacterial infections like meningitis, [[peritonitis]], and [[septic arthritis]].

#### General Principles of Collection
*   **Aseptic Technique:** All specimens must be collected under strict aseptic conditions to avoid contamination with the patient's normal skin flora or environmental bacteria.
*   **Timing:** Specimens should ideally be collected **before** the administration of any antibiotics to ensure maximum yield of the [[Bacterial Food Poisoning#Etiological Agent|etiological agent]].
*   **Containers:** Collect the fluids in tightly sealed, sterile, leak-proof screw-capped containers.
*   **Volume:** Ensure adequate volume for comprehensive testing, which typically includes [[Carcinoma of Oral Cavity and Tongue#Microscopy|microscopy]], bacteriological culture, [[Streptococcus pyogenes#Antigen Detection|antigen detection]], and biochemical analysis.

#### Site-Specific Collection Methods

**1. Cerebrospinal Fluid (CSF)**
*   **Procedure:** Collected via [[lumbar puncture]] by a trained physician under strict sterile conditions.
*   **Aliquot Distribution:** The fluid is usually divided into three sterile tubes to prevent contamination of the culture sample by incidental skin flora introduced during the needle insertion:
    *   **Tube 1:** Used for biochemical analysis (protein and glucose content).
    *   **Tube 2:** Used for microscopy (Gram stain, cell count, and differential).
    *   **Tube 3:** Dedicated exclusively for bacteriological culture and rapid antigen detection tests (e.g., latex agglutination test).
*   **Special Note:** For suspected [[tuberculous meningitis]], a larger volume of CSF is preferred. The sample should be observed for the formation of a cobweb coagulum on standing, which is highly suggestive of *[[Mycobacterium tuberculosis]]*.

**2. Pleural, Peritoneal, and Synovial Fluids**
*   **Procedure:** Collected by direct needle aspiration techniques, such as thoracentesis (for pleural fluid), paracentesis (for peritoneal fluid), or arthrocentesis (for synovial fluid).
*   **Handling:** Purulent exudates or clear fluids are drawn into a sterile syringe. The needle is safely removed, and the fluid is immediately transferred into a sterile container. 
*   **Enrichment:** Because the bacterial load might be extremely low in certain serous fluids, a portion of the specimen should be directly inoculated into blood culture bottles (containing Brain Heart Infusion broth or BHI broth) at the bedside to increase the diagnostic yield.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step aseptic collection of serous fluids from patient preparation and site disinfection to laboratory transport

#### Specimen Transport and Storage
*   **Immediate Delivery:** All serous fluids must be transported to the microbiology laboratory and processed immediately. Delays can lead to the death of the pathogens or overgrowth of contaminants.
*   **Temperature Restrictions:**
    *   **NEVER refrigerate CSF.** Cold temperatures rapidly kill fragile, fastidious pathogens such as *[[Haemophilus influenzae]]* and *[[Neisseria meningitidis]]*. If a processing delay is inevitable, CSF should be maintained at 37°C (in an incubator) or left at room temperature.
    *   Other sterile body fluids should also be processed promptly; refrigerating them may similarly compromise the recovery of temperature-sensitive bacterial pathogens.
*   **Transport Media:** If an extended delay is anticipated in transport from a peripheral clinic, appropriate transport media (such as Stuart's medium or Amies medium) can be utilized if only swabs are available, though bulk fluid aspiration is vastly superior.

#### Summary of Serous Fluid Collection

| Clinical Specimen | Target Disease | Key Pathogens | Special Instructions |
| :--- | :--- | :--- | :--- |
| **Cerebrospinal Fluid** | Pyogenic meningitis, Tuberculous meningitis | *Neisseria meningitidis*, *Streptococcus pneumoniae*, *Haemophilus influenzae* | Do not refrigerate; divide into 3 portions |
| **Pleural fluid** | [[Pneumonia]] complications, Empyema | *Streptococcus pneumoniae*, *[[Staphylococcus aureus]]*, Anaerobic bacteria | Collect via thoracentesis |
| **Synovial fluid** | Septic arthritis | *Staphylococcus aureus*, *[[Neisseria gonorrhoeae]]* | Inoculate into blood culture bottles if low volume |
| **Peritoneal fluid** | Peritonitis | *[[Escherichia coli]]*, *Bacteroides fragilis* | Direct aspiration; maintain anaerobic transport if required |

#### Mnemonic for Handling CSF
To remember why we **never** chill CSF and the three most common fastidious pathogens that would be destroyed:
**"Cold Hurts Nerves & Spines"**
*   **C**old (Do not refrigerate)
*   **H**aemophilus influenzae
*   **N**eisseria meningitidis
*   **S**treptococcus pneumoniae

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
