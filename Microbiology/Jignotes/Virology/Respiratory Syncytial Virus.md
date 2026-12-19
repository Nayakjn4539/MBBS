---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 211
---

# Respiratory Syncytial Virus

### Classification and Morphology
* **Family:** Paramyxoviridae
* **Subfamily:** Pneumovirinae
* **Genus:** Pneumovirus
* **Genome:** Single-stranded RNA (ssRNA), **negative-sense**, nonsegmented.
* **Symmetry:** Helical nucleocapsid.
* **Envelope:** It is an enveloped virus.
* **Surface Proteins:** 
  * Contains an attachment protein that binds the virus to host cells.
  * Contains an F protein (fusion protein) which allows the virus to enter host cells via a direct membrane fusion process rather than by receptor-mediated endocytosis.
  * *Distinctive Feature:* Unlike other paramyxoviruses, Respiratory syncytial virus **lacks** hemagglutinin and neuraminidase activities.

> [!warning] Diagram Alert
> structural diagram of respiratory syncytial virus showing the helical nucleocapsid, lipid envelope, and the F (fusion) and attachment surface glycoproteins

### Epidemiology and Transmission
* **Transmission:** Spread primarily via respiratory droplets and by contaminated hands carrying the virus to the nose or mouth.
* **Seasonality:** Infections occur primarily during the winter months.
* **Incubation Period:** Averages 4 to 5 days.
* **Immunity:** Repeated infections are common throughout life.

### Pathogenesis and Clinical Manifestations
Respiratory syncytial virus (RSV) is the major viral respiratory tract pathogen in the pediatric population. The clinical presentation varies significantly depending on the age and immune status of the patient.

| Patient Population | Typical Clinical Manifestations |
| :--- | :--- |
| **Infants** | Most important cause of [[bronchiolitis]]; also causes severe [[pneumonia]]. |
| **Young Children** | Can cause pneumonia and is a notable viral cause of [[otitis media]] (middle ear infection). |
| **Healthy Adults** | Usually presents as a mild influenza-like syndrome. |
| **Older Adults & Transplant Recipients** | Can cause severe bronchitis accompanied by pneumonia. |

*Mnemonic to remember RSV targets and diseases:* **ROBP**
* **R**espiratory tract infections (general)
* **O**titis media
* **B**ronchiolitis (major cause in infants)
* **P**neumonia

### Laboratory Diagnosis
The clinical presentation of RSV can mimic other viral infections, so a definitive diagnosis cannot be made solely on clinical grounds. It relies on laboratory findings using nasopharyngeal secretions or washings.
* **Antigen Detection:** Rapid detection of viral antigen directly in nasopharyngeal swab specimens or washings can be achieved using [[Enzyme-Linked Immunosorbent Assay|ELISA]] (enzyme-linked immunosorbent assay) techniques.
* **Molecular Methods:** Detection of viral RNA using [[Dengue|RT-PCR]] (reverse transcription polymerase chain reaction) is highly sensitive and specific.
* **Viral Culture:** The virus can be isolated in tissue culture from nasopharyngeal secretions, but this method is generally more difficult and time-consuming.

### Treatment and Prevention
* **Treatment:** The only specific [[Influenza#Antiviral Therapy|antiviral therapy]] available for RSV is [[ribavirin]], which is administered by aerosol. However, this treatment offers only moderate clinical benefit and is generally reserved for severe cases. Management is otherwise supportive.
* **Prevention:**
  * **Hygiene:** Careful handwashing and avoiding contact with infected individuals are the primary preventive measures.
  * **Vaccination:** Currently, **no vaccine** is available to prevent RSV infection.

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
