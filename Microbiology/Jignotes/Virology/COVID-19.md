---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 227
---

# COVID-19

### Virology and Morphology of COVID-19

COVID-19 is caused by a novel member of the Coronavirus family. The virus is characterized by its distinct structure and predilection for the [[Examination of the Newborn#Respiratory System|respiratory system]].

*   **Viral Family:** Coronaviridae
*   **Genome:** Positive-sense, single-stranded RNA (ssRNA) 
*   **Structure:** Enveloped virus. 
*   **Morphological Hallmarks:** Possesses long, petal-shaped Spike receptors on its surface, which give the virus a characteristic "crown" (corona) appearance under an [[electron microscope]].

> [!warning] Diagram Alert
> Diagram of the SARS-CoV-2 virion highlighting the Spike (S), Envelope (E), Membrane (M) proteins, and the inner RNA-dependent RNA polymerase (RdRp) bound to the RNA genome

### Clinical Manifestations

Infection predominantly presents as a respiratory illness. 
*   **Primary Presentation:** Classically causes Viral Atypical Pneumonia.
*   **Pathology:** Affects the interstitial spaces of the lungs.
*   **Symptoms:** Patients typically present with cough and dyspnea, characteristically lacking the dense lung consolidation seen in typical bacterial pneumonia.

### Diagnostic Gene Targets

Molecular confirmation of COVID-19 relies on the identification of specific viral genes. The primary gene targets for the confirmation of the disease include:

| Protein Target | Gene Designation | Function / Note |
| :--- | :--- | :--- |
| **Spike protein** | S gene | Major surface glycoprotein, target of neutralizing antibodies |
| **Envelope protein** | E gene | Structural component of the viral envelope |
| **Membrane protein** | M gene | Abundant structural protein of the viral envelope |
| **RNA-dependent RNA polymerase** | RdRp gene | Essential enzyme for viral RNA replication |

> **Mnemonic for COVID-19 Gene Targets:**
> **M**any **S**erious **R**espiratory **E**vents
> (**M**embrane, **S**pike, **R**dRp, **E**nvelope)

### Laboratory Diagnosis

Accurate and timely diagnosis is heavily reliant on appropriate sampling and approved testing modalities.

*   **Specimen Collection:** The preferred samples are a nasopharyngeal swab or an oropharyngeal swab.
*   **Recommended Tests for Clinical Diagnosis:**
    *   **Real time PCR** (RT-PCR)
    *   **[[COVID-19|Truenat]]** (Chip-based automated RT-PCR)
    *   **[[Streptococcus pyogenes#Antigen Detection|Antigen detection]]**
*   *Crucial Clinical Note:* **Antibody detection** is *not* utilized for the acute clinical diagnosis of COVID-19 disease, as antibodies take time to develop and only indicate past exposure or vaccination.

### Hospital Infection Control and PPE

Due to the highly contagious nature of the virus via droplets and aerosols, strict [[Transmission based Precautions#Transmission-Based Precautions|transmission-based precautions]] must be adhered to by all healthcare workers. 

While examining a stable patient with COVID-19, the following [[Hospital Infection Control|Personal Protective Equipment]] (PPE) components are strictly required:
1.  **N95 mask** (provides respiratory protection against aerosols)
2.  **Gown** (prevents body and clothing contamination)
3.  **Goggles** (protects the conjunctival mucosa from droplet exposure)
4.  **[[Gloves]]** (prevents contact transmission)

### Vaccines and Prophylaxis

Prevention of severe COVID-19 relies heavily on active immunization. Major types of vaccines include:
*   **Covishield:** A subunit vaccine specifically targeting the S Antigen (Spike protein).
*   **Covaxin:** An inactivated or killed vaccine comprising the whole virion.

### Post-COVID Complications

A highly notable and severe complication associated with the recovery phase of COVID-19 is invasive fungal infection.
*   **Post-COVID Mucormycosis:** Patients are at a high risk of developing Rhino-orbital-cerebral mucormycosis (often presenting with black necrotic lesions).
*   **Risk Factors:** This complication is highly associated with the use of systemic steroids during COVID-19 treatment, underlying [[Diabetic Ketoacidosis]] (DKA), and iron therapy.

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
