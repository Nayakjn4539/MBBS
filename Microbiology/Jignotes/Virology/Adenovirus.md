---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 205
---

# Adenovirus

**Morphology and General Properties**

- **Family:** [[Adenovirus|Adenoviridae]]
- **Genome:** Double-stranded linear DNA (`dsDNA).
- **Envelope:** Non-enveloped (naked) virus.
- **Symmetry:** `Icosahedral symmetry.
- **Size:** 70–90 nm in diameter.
- **Appearance:** Described as "space vehicle shaped" or "satellite shaped" under `electron microscopy. It features long antenna-like structures (`glycoprotein spikes or fibers) projecting from the vertices of the `icosahedral capsid which help in binding to the host cell.
- **Replication:** Occurs completely within the [[nucleus]] of the infected `host cell.

> [!warning] Diagram Alert
> structural diagram of adenovirus showing an icosahedral naked capsid with long protruding glycoprotein spikes resembling a space vehicle or satellite

**Pathogenesis and Transmission**

- **Routes of Transmission:** Spread via `respiratory droplets, `fecal-oral route, direct contact, and contaminated `fomites.
- **Target Cells:** The virus replicates highly effectively within the [[Simple diffusion|epithelial cells]] of the respiratory tract, gastrointestinal (GI) tract, eye, urinary bladder, and liver.
- **Pathology:** Disease symptoms relate primarily to the direct killing of these epithelial cells. While local infections are extremely common, systemic infections are rare in immunocompetent individuals.

**Clinical Manifestations**
Adenoviruses cause a wide range of diseases depending on the specific serotype involved. Over 50 human serotypes are identified, and most individuals are infected by several types by adulthood.

**Table: Major Clinical Syndromes and Associated Serotypes**

| Clinical Syndrome                  | Commonly Associated Serotypes | Key Clinical Features                                                                                    |
| :--------------------------------- | :---------------------------- | :------------------------------------------------------------------------------------------------------- |
| **Acute Respiratory Disease**      | Types 4, 7, 11, 21            | Often seen in military recruits and closed populations. Can present as [[atypical pneumonia]].           |
| **Pharyngoconjunctival fever**     | Types 3, 7                    | Characterized by a classic triad of fever, `pharyngitis, and [[conjunctivitis]].                         |
| **Epidemic keratoconjunctivitis**  | Types 8, 19, 37               | Highly contagious severe eye infection; presents with red eyes, photophobia, and foreign body sensation. |
| **Infantile Gastroenteritis**      | Types 40, 41                  | Common cause of watery diarrhea in infants and young children.                                           |
| **Acute hemorrhagic cystitis** | Types 11, 21                  | Seen primarily in young boys; presents with acute [[hematuria]] (blood in urine).                        |

_Other Notable Manifestations:_

- **[[Myocarditis]]** / Left ventricular dysfunction in both children and adults.
- **Severe / Fatal [[Pneumonia]]** and disseminated disease in immunocompromised individuals (e.g., patients with [[AIDS]] or organ transplant recipients).

> **Mnemonic for Adenovirus Clinical Presentations:**
> **A D E N O**
> **A**cute respiratory disease
> **D**iarrhea (Gastroenteritis in infants)
> **E**ye infections (Epidemic keratoconjunctivitis & Pharyngoconjunctival fever)
> **N**aked (non-enveloped) virus
> **O**ccupational risk (Military recruits) / **O**rinary tract (Hemorrhagic cystitis)

**Laboratory Diagnosis**
Routine diagnosis is typically reserved for epidemic outbreaks or severe nosocomial infections.

- **Specimens:** `Throat swab, `conjunctival swab, stool, or urine, depending on the site of infection.
- **Microscopy & Cytopathology:**
  - Shows rounding and grape-like clustering of swollen cells.
  - Exhibits granular clumping `cytopathic effect (CPE) in cell cultures.
  - Typical intranuclear inclusion bodies can be observed in infected cells.
- **Antigen Detection:** [[Enzyme-linked immunosorbent assay]] (ELISA) is widely used for the direct detection of viral antigens, particularly in stool specimens. `Direct immunofluorescence is highly useful for conjunctival smears.
- **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] ([[PCR]]) allows for rapid, sensitive, and specific detection of viral DNA.
- **Virus Isolation:** Can be cultivated using primary human embryonic kidney cell lines, A549, HEp-2, HeLa, and KB cell lines.
- **Serotyping:** Achieved via [[Neutralization Tests#Neutralization Test|neutralization test]] or hemagglutination inhibition test using type-specific antisera.

**Treatment and Prevention**

- **Treatment:** No specific [[Influenza#Antiviral Therapy|antiviral therapy]] is currently available. Management is primarily supportive and symptomatic.
- **Prevention:**
  - Strict hand hygiene and contact precautions to prevent outbreaks (especially for ocular and enteric spread).
  - **Vaccine:** A live, unattenuated oral vaccine containing Adenovirus type 4 and `Adenovirus type 7 is available but is licensed strictly for use in `military personnel to prevent epidemic respiratory disease outbreaks in boot camps. It is not available or recommended for the general public.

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
