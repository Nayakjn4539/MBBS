---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 212
---

# Rubella virus

### Rubella Virus (German Measles)

**Taxonomy and Morphology**
*   **Family:** Togaviridae
*   **Genus:** Rubivirus 
*   **Genome:** Positive-sense, single-stranded, nonsegmented RNA genome (+ssRNA).
*   **Symmetry:** Icosahedral nucleocapsid.
*   **Envelope:** Present (contains lipid membrane derived from host).

**Transmission**
*   **Route of Entry:** Exclusively transmitted from person to person via respiratory droplets or direct contact with respiratory secretions.
*   **Vertical Transmission:** Transplacental transmission occurs from an infected mother to the fetus.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of Rubella virus from respiratory droplet inhalation to primary replication in the nasopharynx, subsequent viremia, and transplacental spread to the fetus

### Pathogenesis 
1.  **Initial Infection:** The virus infects the respiratory epithelium and replicates in the local lymphoid tissue of the upper respiratory tract.
2.  **Viremia:** The virus spreads to the blood, leading to a systemic viremic phase.
3.  **Dissemination:** From the blood, the virus seeds into multiple target organs, most notably the skin (causing rash) and synovial fluid (causing joint pain).
4.  **Placental Crossing:** In pregnant females, the virus readily crosses the placenta and replicates within fetal tissues, severely altering normal organogenesis and causing widespread cytopathology.

### Clinical Manifestations

#### 1. Acquired Rubella (German Measles)
Most infections are mild or entirely subclinical. When symptomatic, it presents as a mild childhood exanthem.
*   **Prodrome:** Low-grade fever, malaise, and mild upper respiratory symptoms.
*   **Lymphadenopathy:** Prominent and characteristic occipital lymphadenopathy and postauricular lymphadenopathy.
*   **Enanthem:** Forchheimer spots (petechial, reddish spots seen on the soft palate).
*   **Exanthem:** A generalized maculopapular rash that starts on the face and spreads slowly down to the trunk and lower extremities. It is less intense and shorter-lived than the measles (rubeola) rash.

#### 2. Congenital Rubella Syndrome (CRS)
The primary medical significance of the Rubella virus lies in its potent teratogenic effects on the developing fetus. Infection of a non-immune pregnant woman in the **first trimester** poses the highest risk for severe congenital malformations.

> **Mnemonic:** Classic Triad of CRS can be remembered as **CDC**
> *   **C** - Cataracts
> *   **D** - [[Sensorineural Deafness|Deafness]]
> *   **C** - Cardiac abnormalities

**Major Clinical Findings in CRS:**
*   **Ocular Defects:** Cataracts, [[glaucoma]], and retinopathy.
*   **Auditory Defects:** [[Sensorineural hearing loss]] (SNHL) (the most common single defect).
*   **Cardiac Defects:** [[Patent ductus arteriosus]] (PDA) and pulmonary artery stenosis.
*   **Neurological Defects:** Microcephaly and mental retardation.
*   **Other Findings:** "Blueberry muffin" skin lesions (due to extramedullary hematopoiesis), [[Chronic Liver Disease|hepatosplenomegaly]], and bone radiolucencies.

### Laboratory Diagnosis

| Diagnostic Method | Description |
| :--- | :--- |
| **Serology** (Gold Standard) | Detection of specific antiviral antibodies using [[Enzyme-Linked Immunosorbent Assay\|ELISA]]. The presence of **IgM antibodies** indicates recent/acute infection. A **fourfold rise in IgG titer** between acute and convalescent sera also confirms diagnosis. |
| **Antigen Detection** | Hemagglutination inhibition (HAI) testing can be utilized for antibody or antigen assessment. |
| **Molecular Methods** | Reverse transcription polymerase chain reaction (RT-PCR) to detect viral RNA in respiratory secretions, amniotic fluid, or neonatal urine/saliva. |
| **Viral Isolation** | Rarely performed routinely. The virus can be grown in monkey or rabbit cell lines. Because it is non-cytopathic, growth is detected via viral interference (inoculated cells become resistant to the cytopathic effects of a challenge virus like Echovirus). |

### Treatment and Prevention

*   **Treatment:** No specific antiviral therapy exists for Rubella. Treatment is purely supportive and symptomatic.
*   **Vaccine:** Prevention relies heavily on the highly effective [[Combined Vaccines\|Live attenuated vaccine]].
    *   **Strain:** RA-27/3 strain is primarily used.
    *   **Administration:** It is administered subcutaneously as part of the trivalent MMR vaccine (Measles, Mumps, Rubella).
    *   **Schedule:** Given to children initially at 12–15 months of age and a booster dose at 4–6 years of age.
    *   **Precautions:** Because it is a live virus, the vaccine is **absolutely contraindicated in pregnancy** and in severely immunocompromised individuals. Women of childbearing age should avoid pregnancy for at least 4 weeks (1 month) following vaccination.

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
