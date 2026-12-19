---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 215
---

# Coxsackie Virus

### General Properties and Classification
Coxsackieviruses belong to the Family Picornaviridae and the Genus Enterovirus. They are small, simple viruses with the following characteristics:
*   **Genome:** Single-stranded positive-sense RNA genome
*   **Structure:** Non-enveloped icosahedral nucleocapsid (naked virus)
*   **Stability:** Highly resistant to the acidic environment of the stomach (low pH), allowing survival in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Receptor:** Uses Intercellular adhesion molecule 1 (ICAM-1) as a cellular receptor (specifically observed in serotypes A13, A18, and A21).

> [!warning] Diagram Alert
> Schematic representation of the non-enveloped icosahedral structure of a Picornavirus showing the single-stranded positive-sense RNA genome inside

### Pathogenesis and Transmission
The disease process involves primary replication at the entry site, followed by systemic dissemination:
1.  **Transmission:** Primarily via the fecal-oral route (ingestion of contaminated food or water). It can also spread via inhalation of infectious respiratory aerosols.
2.  **Primary Replication:** The virus enters and multiplies locally in the mucosa of the [[oropharynx]] and the lymphoid tissues of the gastrointestinal tract.
3.  **Viremia:** The virus escapes into the bloodstream (producing viremia) and disseminates to peripheral target tissues.
4.  **Target Organs:** Depending on the viral strain, it establishes infection in the [[heart]], [[central nervous system]] (CNS), skeletal muscles, skin, or meninges.

### Classification of Coxsackieviruses
Based on their pathogenic potential when inoculated into suckling mice, Coxsackieviruses are divided into two major groups: **Group A** and **Group B**.

| Feature | Group A Coxsackieviruses | Group B Coxsackieviruses |
| :--- | :--- | :--- |
| **Number of Serotypes** | 24 (numbered 1–24, but 23 is missing) | 6 (numbered 1–6) |
| **Pathology in Suckling Mice** | Causes Flaccid paralysis and generalized myositis | Causes Spastic paralysis and focal muscle lesions |
| **Primary Clinical Associations**| Surface manifestations (Skin/Mucosa/Eye) | Internal organ manifestations (Heart/Pleura) |

*Mnemonic to remember disease groups:* 
*   **Group A** = **A**irway & **A**ppendages (Herpangina, Hand-Foot-Mouth, Conjunctivitis) + fl**A**ccid paralysis in mice.
*   **Group B** = **B**ody/Chest (**B**ornholm disease), **B**eating heart (Myocarditis) + **B**rain (Meningitis).

### Clinical Syndromes
#### 1. Group A Coxsackievirus Infections
*   **[[Enteroviruses#Herpangina|Herpangina]]:** A severe vesicular pharyngitis characterized by intense swelling of the throat, fever, and painful vesicles on the soft palate and fauces.
*   **Hand-foot-and-mouth disease (HFMD):** Presents with a characteristic maculopapular rash or vesicular rash on the palms, soles, and oral mucosa. (Note: Also caused by Enterovirus 71).
*   **[[Acute hemorrhagic conjunctivitis]]:** Specifically caused by **Coxsackievirus A24** (along with Enterovirus 70). It presents as a highly contagious, self-limiting subconjunctival hemorrhage.

#### 2. Group B Coxsackievirus Infections
*   **Pleurodynia:** Also known as **Bornholm disease** or **Epidemic myalgia**. It presents with sudden fever and abrupt, stabbing chest pain (pleuritic pain) due to muscle involvement.
*   **[[Myocarditis]] and [[Pericarditis]]:** Caused predominantly by serotypes B1–B5. These viruses are a leading cause of viral heart disease, potentially leading to [[heart failure]] or [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
*   **Severe Respiratory Infections:** Serotypes B4 and B5 are associated with [[pneumonia]].

#### 3. Overlapping Syndromes (Caused by Both Groups)
*   **Aseptic Meningitis:** Coxsackieviruses are a major cause of [[viral meningitis]] (mostly Group B1-B6 and Group A7, A9) in children. It is generally milder than bacterial meningitis and presents with normal cerebrospinal fluid glucose levels.
*   **Nonspecific Illnesses:** Mild upper respiratory infections, common cold symptoms, and gastroenteritis.

### Laboratory Diagnosis
*   **Specimen Collection:** Throat swabs, feces/stool samples, and [[cerebrospinal fluid]] (Organization Of Nervous System) depending on the clinical presentation.
*   **Viral Isolation & Culture:** 
    *   Can be isolated using Primary monkey kidney cell lines.
    *   Characteristic viral cytopathic effect (CPE) shows rapid crenation and diffuse rounding/degeneration of the entire cell sheet.
    *   Inoculation into suckling mice is historically diagnostic based on the type of paralysis produced (flaccid vs. spastic).
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]) and Reverse transcriptase PCR ([[Dengue|RT-PCR]]) to detect viral RNA genome directly from CSF or stool.
*   **Serology:** Demonstration of a four-fold rise in specific antibody titer in paired acute and convalescent sera using [[Enzyme-linked immunosorbent assay]] (ELISA).

> [!warning] Diagram Alert
> Flowchart demonstrating the diagnostic algorithm for Coxsackievirus: from specimen collection (Stool/CSF) -> RT-PCR or Cell Culture -> Observation of CPE (Crenation) -> Serotyping

### Treatment and Prevention
*   **Treatment:** No specific antiviral agents are currently available. Management is strictly supportive (e.g., [[Teratology and prescribing in pregnancy#Analgesics|analgesics]], antipyretics, and fluid replacement). 
*   **Prevention:** No vaccines are currently available. Prevention relies heavily on good personal hygiene, frequent handwashing, and proper disposal of infectious waste to interrupt the fecal-oral transmission cycle.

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
