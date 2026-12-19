---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 225
---

# Rota Virus

### Classification and Morphology
*   **Family**: Reoviridae. 
*   **Genome**: Contains 10 to 12 segments of linear double-stranded RNA (dsRNA). Specifically, [[Acute Diarrhoeal Diseases|Rotavirus]] has 11 RNA segments, each coding for a single viral protein.
*   **Structure**: Spherical, nonenveloped virus demonstrating icosahedral symmetry, measuring approximately 60-80 nm in diameter.
*   **Capsid**: Possesses a characteristic sharp-edged triple-shelled capsid.
*   **Microscopic Appearance**: Under electron microscopy, it exhibits the appearance of a wheel with spokes radiating from a central hub to a smooth outer rim (the name is derived from the Latin word *rota*, meaning wheel). It also contains channels connecting the outer surface to the inner core, aiding in RNA transcription.

> [!warning] Diagram Alert
> Electron micrograph and schematic diagram showing the triple-shelled, wheel-like structure of Rotavirus

### Viral Replication
*   **Site**: The entire replication cycle occurs within the host cell cytoplasm.
*   **Process**:
    *   Following attachment and cellular uptake, the virion becomes partially uncoated within a lysosome.
    *   The particle inherently contains all necessary enzymes, including an RNA-dependent RNA polymerase, to synthesize capped and methylated positive-strand RNA transcripts.
    *   These positive strands serve a dual purpose: acting as [[Transcription|messenger RNA]] (mRNA) for translation into viral proteins, and serving as templates for the synthesis of new negative-strand RNA.
    *   **Genetic Reassortment**: Due to its segmented genome, coinfection of a single host cell with two different rotavirus strains can result in the reassortment of the RNA segments, leading to the emergence of novel viral strains.
    *   **Release**: Mature virions are released via cell lysis, which accounts for the lack of a [[HIV infection of T cell#Viral Envelope|viral envelope]].

### Epidemiology and Transmission
*   **Target Population**: It primarily affects infants and young children (up to 2 years of age) and is responsible for approximately 50% of cases of severe [[Epidemiology & control of acute diarrheal disease|diarrhea]] in this demographic. 
*   **Transmission**: Infection is acquired via the fecal-oral route, typically following the ingestion of contaminated food and water, or via contact with contaminated environmental surfaces.
*   **Seasonality**: In temperate climates, rotavirus infections exhibit a seasonal pattern, peaking during the late fall, winter, and early spring (November to March in the US).
*   **Environmental Stability**: The infectious particles are highly stable and can survive for extended periods on fomites and surfaces.

### Clinical Manifestations
*   **Symptoms**: Causes severe [[viral gastroenteritis]]. Clinical presentation is marked by:
    *   Watery, non-bloody diarrhea
    *   Nausea and vomiting
    *   Abdominal pain
*   **Complications**: Rapid fluid loss can lead to severe dehydration and electrolyte imbalance, which may be fatal if not promptly managed.
*   **Variants**: Group A rotaviruses are the most common worldwide, whereas Group B rotaviruses have been associated with large outbreaks of severe gastroenteritis primarily affecting adults in China.

### Laboratory Diagnosis
A stool specimen collected early in the course of the illness is the most ideal clinical sample. 

| Diagnostic Method | Description & Utility |
| :--- | :--- |
| **[[Streptococcus pyogenes#Antigen Detection\|Antigen Detection]]** | Direct detection of viral antigen in stool using [[Enzyme-Linked Immunosorbent Assay\|ELISA]] or latex agglutination assays. It is rapid, highly specific, and the most common routine diagnostic test. |
| **[[Newer Diagnostic Methods of Parasites#Molecular Methods\|Molecular Methods]]** | [[Dengue\|RT-PCR]] (Reverse transcriptase polymerase chain reaction) is the most sensitive method available for detecting rotavirus RNA in stool. |
| **Immunoelectron Microscopy** | Used to directly visualize the characteristic "wheel with spokes" appearance of the viral capsid. |
| **Viral Assays / Typing** | C serotypes and P genotypes can be determined utilizing RNA sequence typing and [[neutralization tests]] for epidemiological tracking. |

*Note: Isolation of the virus via tissue culture is difficult (requiring rolling techniques to enhance replication) and is not routinely used for clinical diagnosis.*

### Treatment and Prevention
*   **Treatment**: There is no specific [[Influenza#Antiviral Therapy|antiviral therapy]] available. Management is strictly supportive, relying on rapid fluid and electrolyte replacement (e.g., [[Common homemade oral rehydration solution|oral rehydration solution]]) to manage and prevent dehydration.
*   **Prevention**:
    *   **Vaccination**: A highly effective live attenuated vaccine is available and forms a core component of the routine infant immunization schedule.
    *   **Infection Control**: Strict adherence to [[hand hygiene]] and improved sanitation practices are essential to prevent transmission.

**Mnemonic to Remember Rotavirus:**
**ROTA**
**R** – Reoviridae family / RNA segments (11 segments of dsRNA)
**O** – Oral-fecal transmission
**T** – Triple-shelled capsid / Toddlers and infants most affected
**A** – Attenuated live vaccine available for prevention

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
