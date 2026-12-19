---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 204
---

# Variola

### Morphology and Classification
*   **Family:** Poxviridae
*   **Genus:** Orthopoxvirus 
*   **Species:** Variola virus (causative agent of Smallpox)
*   **Genome:** Double-stranded DNA (dsDNA), linear, encoding >200 polypeptides.
*   **Symmetry & Shape:** Complex symmetry, largest of the medically important viruses. Often described as having a brick-shaped or oval morphology. 
*   **Replication Site:** Unlike most Oncogenic DNA Virus that replicate in the nucleus, Variola virus carries its own transcriptases and enzymes for replication, allowing it to replicate entirely within the [[cytoplasm]] of the host cell.

### Pathogenesis and Clinical Course
Variola virus exclusively infects humans; there is no animal reservoir.

1.  **Entry and Primary Replication:** 
    *   The virus enters via the [[upper respiratory tract]] through droplet inhalation or direct contact with contaminated surfaces/fomites.
    *   Initial multiplication occurs in the respiratory epithelium and regional lymph nodes.
2.  **Viremia and Dissemination:** 
    *   Spreads through the blood (viremia) to the small blood vessels in the skin and reticuloendothelial organs.
3.  **Incubation Period:** Approximately 12 days (ranges 7–14 days) and is completely asymptomatic.
4.  **Clinical Symptoms (Prodrome & Rash):**
    *   **Initial phase:** Abrupt onset of high fever, chills, and severe myalgia.
    *   **Eruptive phase:** Development of a distinctive rash that progresses uniformly: Macules $\rightarrow$ Papules $\rightarrow$ Vesicles (often umbilicated) $\rightarrow$ Pustules $\rightarrow$ Scabs.
    *   *Note:* The lesions typically appear simultaneously and evolve at the same rate in a given area.
5.  **Complications and Mortality:** 
    *   Fatal in approximately 30% of infected individuals.
    *   Death generally results from cardiovascular collapse, severe bleeding (hemorrhagic variants), and secondary bacterial infections.

> [!warning] Diagram Alert
> Flowchart detailing the timeline of Smallpox infection: Respiratory entry -> Lymph node replication -> Viremia -> High Fever (Day 12) -> Rash evolution (Macules to Scabs) -> Resolution or Death

### Laboratory Diagnosis
Because the disease has been eradicated, suspected cases are handled exclusively in high-containment reference laboratories.

*   **Microscopy:** Observation of characteristic DNA-containing intracytoplasmic inclusion bodies (such as Guarneri bodies or Paschen bodies) in cells scraped from skin lesions. 
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) is the most sensitive and specific diagnostic method for detecting viral DNA in clinical specimens.
*   **Virus Isolation:** Cultivation in specific cell lines or on the chorioallantoic membrane of embryonated eggs (produces characteristic pocks).

### Prevention and Global Eradication
Smallpox holds the historic distinction of being the first and only infectious disease to be successfully eradicated from the globe. The vaccine utilized a related, less virulent Orthopoxvirus called [[Poxviruses#Vaccinia Virus|Vaccinia virus]].

**Factors that Facilitated the Successful Eradication of Smallpox**

| Factor | Description |
| :--- | :--- |
| **Antigenic Stability** | Existed as a single antigenic type. Did not undergo rapid mutations or antigenic shifts. |
| **Strict Human Tropism** | Humans were the sole natural host. No animal reservoir existed to maintain the virus in nature. |
| **Effective Vaccine** | A highly effective, stable live attenuated vaccine (Vaccinia virus) was available globally. |
| **No Asymptomatic Carriers** | Every infected individual developed visible disease, allowing easy identification and isolation. There were no persistent or latent carrier states. |
| **High Emotional Impact** | The severely lethal and disfiguring nature of the disease galvanized strong global cooperation and political will. |

> **Mnemonic for Smallpox Eradication Success:**
> **S.A.V.E.D.**
> **S**ingle antigenic type
> **A**nimal reservoir absent 
> **V**accine highly effective 
> **E**vident cases only (No asymptomatic shedders)
> **D**isfiguring and lethal (High public health motivation)

### Vaccine Complications
Although highly effective, the Vaccinia virus vaccine (a live virus) is associated with severe complications in certain populations:
*   **Generalized vaccinia:** Widespread rash, particularly dangerous for individuals with underlying eczema (Eczema vaccinatum).
*   **Progressive vaccinia (Vaccinia necrosum):** Often fatal tissue necrosis at the vaccination site, seen almost exclusively in immunocompromised individuals.
*   **Postvaccinal encephalitis:** A rare, severe autoimmune neurological complication with a high mortality rate.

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
