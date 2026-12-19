---
status: pending
tags: []
subject: Microbiology
topic: Virology
up: 219
---

# Chikungunya Virus

### Classification and Morphology
Chikungunya virus belongs to the family Togaviridae and the genus Alphavirus. It is part of the fever-arthritis group of alphaviruses.
*   **Genome:** Positive-sense, single-stranded RNA (ssRNA) that is nonsegmented.
*   **Symmetry & Structure:** It possesses an icosahedral nucleocapsid surrounded by a lipid [[HIV infection of T cell#Viral Envelope|viral envelope]]. 

### History and Terminology
The name "Chikungunya" is derived from the Makonde word *"kungunyala"*, which translates to "that which bends up or gets folded". This perfectly describes the characteristic stooped posture of patients suffering from the severe arthralgia (joint pain) induced by the infection.

### Epidemiology and Genotypes
Chikungunya is a re-emerging disease historically endemic to Asia and Africa. There are three recognized genotypes of the Chikungunya virus:
1.  **West African genotype**.
2.  **East African genotype**.
3.  **Asian genotype** (historically caused most Indian cases prior to 1973).

*Note:* The massive Reunion outbreak and most current global outbreaks (including in India) are caused by a mutated strain closely related to an East African genotype originating from Kenya.

### Transmission and Life Cycle
The disease is primarily transmitted to humans by the bite of an infected [[Community Medicine/Jignotes/COMMUNICABLE DISEASES/Aedes aegypti index|Aedes mosquito]], primarily [[Medical Entomology Mosquitoes\|Aedes aegypti]] and Aedes albopictus, which are daytime biters. Rarely, transmission can occur vertically (mother to fetus) or via [[Cross Matching and Principles of Blood Transfusion|blood transfusion]].

The virus is maintained in the environment through two distinct transmission cycles:
*   **Urban cycle:** During epidemics, humans serve as the primary reservoir, and transmission occurs directly between humans and the Aedes aegypti mosquito.
*   **Sylvatic cycle:** Occurs in African forests where wild primates (like monkeys) serve as the reservoir, and forest mosquito species (such as *Aedes furcifer* and *Aedes taylori*) act as the vectors.

> [!warning] Diagram Alert
> Flowchart demonstrating the Urban Cycle (Human <-> Aedes aegypti) and the Sylvatic Cycle (Wild Primates <-> Forest Aedes species) of Chikungunya virus transmission

### Pathogenesis and Clinical Features
Following inoculation by a mosquito bite, the patient develops a primary viremia. The virus is then seeded into various target organs, most notably the joints, leading to its characteristic clinical syndrome. 

| Clinical Features | Description |
| :--- | :--- |
| **Primary Symptoms** | Acute onset of high-grade fever accompanied by severe, debilitating arthralgia (joint pain). |
| **Additional Features** | Nonspecific flu-like symptoms, myalgia, and maculopapular rash. |
| **Biological Markers** | Increased levels of Interleukin-1 beta (IL-1β) and Interleukin-6 (IL-6). <br> Decreased levels of RANTES (Regulated on activation, normal T cell expressed and secreted). |

> **Mnemonic for Chikungunya Features: CHIK**
> **C** - **C**rippling joint pain (Arthralgia) / **C**hronic arthritis
> **H** - **H**igh fever
> **I** - **I**L-1β and IL-6 are increased (while RANTES is decreased)
> **K** - **K**ungunyala (Makonde word for "bends up") 

### Laboratory Diagnosis
Diagnosis depends on the timeline of the clinical presentation, utilizing either molecular methods or serology.

**1. Early Diagnosis (0–7 days of illness):**
*   **Molecular Methods:** Real-time RT-PCR is the best and most sensitive method for early detection of viral RNA.
*   **Viral Isolation:** Can be done using mosquito cell lines, though it is usually restricted to reference laboratories.

**2. Late Diagnosis (After 4–7 days):**
*   **Serology (Antibody Detection):** IgM antibodies appear after 4 days of infection and persist for about 3 months. IgG antibodies appear after 2 weeks and last for years.
*   **Method of Choice:** MAC ELISA (IgM antibody capture ELISA) is the best available format, offering excellent sensitivity and specificity with minimal cross-reactivity to other alphaviruses or the Dengue virus.
*   **Interpretation:** Detection of IgM or a four-fold rise in IgG titer in paired acute and convalescent sera is considered significant for active/recent infection. Rapid dipstick tests are also commercially available.

### Treatment and Prevention
*   **Treatment:** There is no specific antiviral therapy; management is purely supportive, relying on analgesics, antipyretics, and fluid replacement for symptom relief. 
*   **Vector Control:** The most critical preventive measure relies on controlling the mosquito vector populations (e.g., eliminating breeding sites) and avoiding mosquito bites.
*   **Vaccines:** While no universally approved vaccine is currently in standard public use, several vaccine trials are ongoing. One notable trial uses a live measles vaccine virus (Schwarz strain) as a vector, into which five structural genes of the Chikungunya virus have been incorporated.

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
