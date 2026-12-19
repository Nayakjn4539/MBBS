---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 563
---

# Mumps

### Virology and Agent Characteristics

The [[Mumps virus]] is an important pathogen belonging to the `Paramyxoviridae family and the `Rubulavirus genus.

- **Genome and Structure:** It is a spherical, pleomorphic, enveloped virus containing a nonsegmented, negative-strand RNA genome and a `helical nucleocapsid.
- **Surface Proteins:** The viral envelope contains two crucial [[glycoproteins]]:
  - `HN protein (Hemagglutinin-Neuraminidase): Facilitates viral attachment to host cell receptors.
  - `F protein (Fusion): Mediates the fusion of the viral envelope with the host cell membrane, allowing the `viral nucleocapsid to enter the cytoplasm.

### Epidemiology and Transmission

- **Reservoir:** Humans are the only natural reservoir for the `Mumps virus`.
- **Transmission:** Highly contagious; spread primarily via `respiratory droplets, `saliva, and direct contact with contaminated `fomites.
- **Infectivity:** Patients are contagious from approximately 1 week before to 1 week after the onset of symptoms (most contagious 1-2 days before symptom onset).

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Mumps virus from droplet inhalation to target organ dissemination via primary and secondary viremia

### Pathogenesis

1.  **Primary Infection:** The virus enters via the respiratory route and initially replicates in the `nasal mucosa and `upper respiratory epithelium.
2.  **Lymphatic Spread:** The virus infects `mononuclear cells and spreads to `regional lymph nodes.
3.  **Viremia:** It enters the bloodstream causing `primary viremia, leading to systemic dissemination.
4.  **Target Organs:** The virus has a strong tropism for `glandular epithelium. It heavily colonizes the [[salivary glands]] (especially the `parotid glands), `testes, [[pancreas]], [[ovaries]], and the [[central nervous system]] (CNS).

### Clinical Manifestations

The incubation period averages 19 days (ranging from 7 to 25 days). Up to one-third to one-half of all infections remain asymptomatic (subclinical) but still contribute to transmission.

| Clinical Condition                       | Frequency                    | Description & Complications                                                                                                                                                  |
| :--------------------------------------- | :--------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Bilateral parotitis**                  | 70–90% of symptomatic cases  | Acute, non-suppurative enlargement of the `parotid glands`. Accompanied by fever, malaise, and myalgia.                                                                      |
| **[[Epididymo-orchitis]]**               | 15–30% of postpubertal males | Inflammation of the `testes`. Usually unilateral, making infertility or `sterility rare, though bilateral infections occasionally occur.                                 |
| **Aseptic meningitis**               | < 10% of cases               | The most common extra-salivary manifestation. Generally self-limiting, but can rarely lead to permanent [[Sensorineural Deafness\|deafness]] due to cranial nerve palsy. |
| **Oophoritis**                           | ~ 5% of postpubertal females | Inflammation of the `ovaries`.                                                                                                                                               |
| **[[Acute Pancreatitis\|Pancreatitis]]** | ~ 4% of cases                | Inflammation of the `pancreas`. Has been occasionally associated with subsequent development of [[Diabetes Mellitus\|diabetes]].                                             |

_Note: In **Atypical mumps** (about 10% of cases), parotitis may be completely absent, and patients may present directly with isolated `aseptic meningitis`._

**Helpful Mnemonic for Mumps Complications:**
**MUMPS**
**M** - [[Acute Bacterial Meningitis|Meningitis]] (Aseptic)
**U** - `Unilateral orchitis (usually)
**M** - [[Breast Feeding\|Mastitis]] / `Myalgia
**P** - `Parotitis / `Pancreatitis`**S** -`Sterility`(rare) /[[Sensorineural hearing loss]]

### Laboratory Diagnosis

Diagnosis is primarily clinical, but laboratory confirmation is critical during outbreaks or atypical presentations.

- **Specimen Collection:**
  - Ideal specimens: Buccal swab or `oral swab (massaging the parotid gland for 30 seconds prior to swabbing increases viral yield).
  - Other fluids: `Saliva`, [[cerebrospinal fluid]] (CSF), `urine, and [[seminal fluid]].
- **Direct Antigen Detection:** Direct immunofluorescence test (Direct IF) on clinical specimens using monoclonal antibodies.
- **Viral Isolation (Culture):**
  - Cultured in `primary monkey kidney cell lines or using the `Shell vial technique.
  - Growth is detected via `cytopathic effect (CPE), characterized by cell rounding and the formation of `multinucleated giant cells, or by `hemadsorption.
- **Molecular Methods:** `Reverse-transcription PCR (RT-PCR) to detect `viral RNA. It is highly sensitive and specific.
- **Serology:** [[Enzyme-Linked Immunosorbent Assay|ELISA]] is widely used to detect Mumps-specific `IgM antibodies (indicating acute infection, detectable up to 60 days) or a four-fold rise in `IgG antibodies.

### Treatment and Prevention

- **Treatment:** There is no specific [[Influenza#Antiviral Therapy|antiviral therapy]] available for Mumps. Management is strictly symptomatic and supportive (analgesics, antipyretics, hydration). `Mumps immunoglobulin is not effective and is not recommended.
- **Prevention (Immunization):**
  - The cornerstone of prevention is the `live attenuated vaccine (e.g., `Jeryl Lynn strain, Urabe strain, or L-Zagreb strain).
  - Routinely administered in childhood as part of the `MMR vaccine (Measles-Mumps-Rubella) or `MMRV vaccine (includes Varicella).
  - Provides long-lasting, often lifelong immunity.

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
