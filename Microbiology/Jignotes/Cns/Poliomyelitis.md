---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 472
---

# Poliomyelitis

### Virology and Morphology

`Poliomyelitis is an acute viral infection caused by the [[Poliovirus]], which targets the central nervous system and can result in severe [[acute flaccid paralysis]].

- **Family:** `Picornaviridae
- **Genus:** `Enterovirus
- **Genome:** Positive-sense, single-stranded, non-segmented `RNA genome.
- **Structure:** Small, non-enveloped, with icosahedral symmetry.
- **Antigenic Types:** There are three antigenically distinct serotypes, and immunity is type-specific:
  - **Type 1 (Brunhilde and Mahoney strains):** The most common serotype responsible for global epidemics and all naturally occurring cases of paralytic polio today.
  - **Type 2 (Lansing strain)**
  - **Type 3 (Leon strain)**

### Transmission

- **Primary Route:** `Feco-oral route (via ingestion of contaminated food and water).
- **Secondary Routes:** Inhalation of `respiratory droplets or, rarely, through conjunctival contact.

### Pathogenesis

The clinical outcome depends largely on the virus's ability to invade the central nervous system.

1.  **Entry and Primary Multiplication:** Following ingestion, the virus enters through the mouth and binds specifically to CD155 receptors present on host cells. It multiplies locally in the intestinal epithelial cells, oropharyngeal mucosa, `tonsils, and `Peyer's patches of the small intestine.
2.  **Lymphatic Spread:** The virus drains into the regional mesenteric lymph nodes and cervical lymph nodes.
3.  **Viremia:**
    - _Primary Viremia:_ The virus spills over into the bloodstream, disseminating to the `reticuloendothelial system (spleen, liver, bone marrow).
    - _Secondary Viremia:_ Extensive viral replication in the reticuloendothelial system causes a secondary, high-titer release into the blood.
4.  **Central Nervous System Invasion:** The virus gains access to the central nervous system either by crossing the `Blood-Brain Barrier during secondary viremia or via retrograde neural spread (e.g., through the glossopharyngeal nerve post-tonsillectomy).
5.  **Neurological Damage:** The virus selectively targets, replicates within, and destroys the [[lower motor neurons]] located in the `anterior horn of the spinal cord and the `brainstem.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of poliovirus from ingestion to central nervous system invasion and motor neuron destruction

### Clinical Manifestations

The clinical presentation of a Poliovirus infection exists on a continuum of severity:

- **Asymptomatic Infection (90–95%):** The vast majority of patients exhibit no clinical illness but shed the virus in their feces, acting as carriers.
- **Abortive Poliomyelitis / Minor Illness (4–5%):** Self-limiting, non-specific febrile illness. Symptoms include fever, malaise, headache, sore throat, myalgia, and nausea.
- **Nonparalytic Poliomyelitis (1%):** Presents as aseptic meningitis. Symptoms include neck stiffness, back pain, headache, and fever. Cerebrospinal fluid analysis reveals a `lymphocytic pleocytosis with normal glucose levels.
- **Paralytic Poliomyelitis (< 1%):** The most severe form, developing days after the minor illness.
  - Presents as descending, asymmetric `acute flaccid paralysis` (AFP).
  - Paralysis characteristically starts in the proximal muscles (e.g., hip) and progresses to the distal extremities, sparing sensation.
  - Loss of deep tendon reflexes is notable.
  - **Tripod sign:** A classic posture where the child sits with flexed hips and both arms extended backward for support.
  - **Bulbar involvement:** Can lead to life-threatening `respiratory paralysis and dysphagia.
- **Postpolio Muscle Atrophy Syndrome:** A recrudescence of weakness, muscle wasting, and paralysis occurring decades (20–40 years) after the initial paralytic episode.

_Mnemonic for Polio clinical outcomes:_
**A**lways **A**void **N**erve **P**aralysis
**A**symptomatic -> **A**bortive -> **N**on-paralytic -> **P**aralytic

### Laboratory Diagnosis

#### Specimen Collection

- **Feces:** The highest yield specimen. The virus is excreted in the stool for up to 6–8 weeks.
- **Throat swabs:** Can yield the virus during the first week of illness.
- **Cerebrospinal Fluid (CSF):** Shows characteristic viral meningitis features (elevated proteins, normal glucose, and `lymphocytic pleocytosis`), though the virus is rarely isolated directly from the CSF.

#### Viral Culture and Identification

- **Cell Culture:** The virus is cultured in a `primary monkey kidney cell line.
- **Cytopathic Effect (CPE):** Appears in 3 to 6 days, characterized by marked crenation, rounding, and degeneration of the entire cell sheet.
- **Serotyping:** The isolated virus is typed using [[neutralization tests]] with type-specific antisera.

#### Molecular and Serological Methods

- **Reverse Transcription Polymerase Chain Reaction (RT-PCR):** Rapidly detects and differentiates wild-type strains from vaccine-derived strains directly in clinical samples.
- **Antibody Detection:** A four-fold rise in antibody titers between acute and convalescent sera, detected via `neutralization tests` or [[enzyme-linked immunosorbent assay]] (ELISA).

### Prophylaxis and Vaccines

Since there is no specific antiviral therapy for poliomyelitis, management is strictly supportive, making prophylactic vaccination the cornerstone of disease control. The `Global Polio Eradication Initiative utilizes two main vaccines:

| Feature                  | Salk Vaccine                                             | Sabin Vaccine                                                                                       |
| :----------------------- | :------------------------------------------------------- | :-------------------------------------------------------------------------------------------------- |
| **Type of Vaccine**      | `Injectable Polio Vaccine (IPV) – Formalin-killed virus  | [[Poliomyelitis\|Oral Polio Vaccine]] (OPV) – Live attenuated virus                                 |
| **Administration Route** | Intramuscular or Subcutaneous                            | Oral                                                                                                |
| **Immunity Induced**     | Induces systemic [[humoral immunity]] (IgG)              | Induces both systemic (IgG) and `mucosal IgA immunity                                               |
| **Herd Immunity**        | Does not provide community/herd immunity                 | Provides strong community immunity through fecal shedding                                           |
| **Use in Epidemics**     | Not useful in controlling an active outbreak             | Vaccine of choice for controlling epidemics                                                         |
| **Safety Profile**       | Completely safe; suitable for immunocompromised patients | Risk of `vaccine-associated paralytic poliomyelitis (VAPP) and `vaccine-derived polioviruses (VDPV) |
| **Cost & Storage**       | More expensive, requires careful storage                 | Cheaper, stabilized with magnesium chloride                                                         |

_Mnemonic for Vaccines:_
**Salk** = **S**hot (Killed, injected)
**Sabin** = **S**wallowed (Live, oral)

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
