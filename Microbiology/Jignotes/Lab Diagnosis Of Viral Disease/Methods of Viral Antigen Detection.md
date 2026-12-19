---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 179
---

# Methods of Viral Antigen Detection

### Principles of Viral Antigen Detection
The detection of a viral antigen in clinical specimens is a direct method of diagnosing a viral infection. 
* It is most effective during the early, acute phase of the illness, typically less than 7 days from the onset of symptoms. 
* These diagnostic methods rely heavily on the specificity of antigen-antibody binding. 
* Antigen detection assays are extremely useful when the suspected pathogen is difficult, dangerous, or slow to isolate via traditional viral culture.

### Core Methods of Antigen Detection

* **[[Enzyme-Linked Immunosorbent Assay]] (ELISA):** Uses specific [[Antibody]] linked to an enzyme that produces a colorimetric change when the target viral antigen is present. It can be standardized to quantitate the amount of virus in a sample, although it may also detect free viral proteins that have not assembled into intact virions.
* **Immunochromatographic Test (ICT):** Also known as a lateral flow assay, this format provides rapid, point-of-care testing directly from patient samples.
* **Direct Immunofluorescence (Direct-IF):** The clinical specimen is mounted on a slide and stained with a specific Antibody tagged with a fluorescent dye. The slide is then viewed under a [[fluorescent microscope]] to detect fluorescing viral particles.
* **[[Radioimmunoassay]] (RIA):** A highly sensitive assay using radioactive labels to quantitate the amount of virus in a sample.
* **Flow Through Assays:** Rapid diagnostic formats that allow the sample to pass through a porous membrane coated with capture Antibody.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step principle of Sandwich ELISA for Viral Antigen Detection

### Clinically Important Viral Antigens
The following are major examples of viral antigens routinely detected in the clinical laboratory:

| **Virus** | **Detected Antigen** | **Specimen Type** | **Preferred Method** |
| :--- | :--- | :--- | :--- |
| **Hepatitis B virus (HBV)** | [[Hepatitis B\|HBsAg]] and HBeAg | Serum | [[Enzyme-Linked Immunosorbent Assay\|ELISA]] / ICT |
| **[[Dengue virus]]** | NS1 antigen | Serum | ELISA / ICT |
| **[[Human Immunodeficiency Virus]] (HIV)** | p24 antigen | Serum | ELISA |
| **[[Acute Diarrhoeal Diseases\|Rotavirus]]** | Rotavirus antigen | Diarrheic stool | ELISA / ICT |
| **[[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]] (CMV)** | pp65 antigen | Serum | ELISA / [[Immunofluorescence]] |
| **[[Rabies virus]]** | Rabies nucleoprotein antigen | Skin biopsies (nape of neck) or Corneal smear | Direct Immunofluorescence |

### Syndromic Approach using Antigen Detection
Direct Immunofluorescence (Direct-IF) is heavily employed for rapid syndromic diagnosis of respiratory infections. By adding a panel of specific Antibody labeled with distinct fluorescent markers, laboratories can simultaneously screen for multiple respiratory pathogens including:
* [[Influenza virus]]
* Rhinoviruses
* [[Respiratory syncytial virus]] (RSV)
* Adenoviruses

### Advantages & Limitations
* **Advantages:** Rapid turnaround time, highly specific, and eliminates the need for maintaining live cell cultures for slow-growing or hazardous viruses.
* **Limitations:** Assays like ELISA and RIA might detect free viral proteins rather than viable, infectious viral particles. While sensitivity is generally favorable, it is often lower than nucleic acid amplification techniques like [[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR). 

> **Mnemonic for Major Viral Antigens Detected in Blood/Stool:**
> **"CHaRgeD with HIV"**
> **C**MV → pp65 antigen
> **H**BV → HBsAg & HBeAg
> **R**otavirus → Stool Rotavirus antigen
> **D**engue → NS1 antigen
> **HIV** → p24 antigen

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
