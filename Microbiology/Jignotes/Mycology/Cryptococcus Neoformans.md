---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 248
---

# Cryptococcus Neoformans

### General Overview & Classification

Cryptococcus neoformans is an encapsulated yeast that acts as a major agent of opportunistic mycoses, particularly in immunocompromised individuals. It is the second most common fungal infection in patients with [[AIDS]] (after [[candidiasis]]).

*   **Taxonomy:** Belongs to the phylum Basidiomycota (produces basidiospores during sexual reproduction). 
*   **Morphology:** True yeast; exists as single, unconnected, spherical to oval cells that reproduce by narrow-based budding. It is uniquely characterized by a prominent polysaccharide capsule.
*   **Species & Serotypes:**
    *   ***C. neoformans* var. *grubii***: Serotype A (Worldwide distribution).
    *   ***C. neoformans* var. *neoformans***: Serotype D (Mostly restricted to Europe).
    *   ***Cryptococcus gattii***: Serotypes B and C (Confined to tropics/subtropics, found in eucalyptus trees).

### Epidemiology and Habitat

*   **Reservoir:** Widely distributed in nature, abundantly found in soil contaminated with avian excreta and pigeon droppings. Birds themselves are not infected.
*   **Transmission:** Occurs via inhalation of aerosolized yeast cells or basidiospores from the environment. There is no human-to-human transmission.
*   **High-Risk Groups:** Individuals with deficient cell-mediated immunity, notably HIV-infected patients (especially when CD4+ T-cell count falls below 100 cells/µL), transplant recipients, and patients with hematological malignancies.

### Virulence Factors

Cryptococcus neoformans possesses several key virulence factors that facilitate immune evasion and dissemination:

1.  **Polysaccharide Capsule:** The principal virulence factor. It is highly antiphagocytic and downregulates the host's local immune responses.
2.  **Melanin Production:** The organism synthesizes [[melanin]] via the enzyme phenyl oxidase. Melanin protects the yeast from oxidative damage by host phagocytes.
3.  **Urease Enzyme:** Facilitates survival within macrophages and promotes CNS invasion.
4.  **Phospholipase:** Degrades host cell membranes to aid tissue invasion.

### Pathogenesis

1.  **Primary Infection:** Inhaled spores enter the lungs. In healthy individuals, this usually results in a mild, asymptomatic, subclinical pulmonary infection that is contained by alveolar macrophages.
2.  **Dissemination:** In immunocompromised hosts, the organism evades phagocytic killing and disseminates via the bloodstream.
3.  **CNS Invasion:** *C. neoformans* has a high neurotropism. It crosses the Blood-Brain Barrier either by migrating directly across the endothelium or by hiding inside host macrophages (acting as a **"Trojan horse"**). 

### Clinical Manifestations

*   **Pulmonary Cryptococcosis:** The most common initial presentation. Often asymptomatic but can present with mild cough and fever.
*   **Cryptococcal Meningitis:** The most dreaded complication. It is a chronic meningitis or [[Acute Bacterial Meningitis|meningoencephalitis]].
    *   *Symptoms:* Headache, fever, malaise, sensory and memory loss, lethargy, and cranial nerve paresis.
    *   *Complications:* Optic nerve involvement can lead to vision loss. 
*   **Cutaneous Lesions:** More common with *C. neoformans* var. *neoformans*. Presents as papules, pustules, or ulcerations.
*   **Osteolytic Bone Lesions:** Rare, but can occur with systemic dissemination.

### Laboratory Diagnosis

> [!warning] Diagram Alert
> Flowchart detailing the step-by-step diagnostic workup for suspected cryptococcal meningitis, from CSF collection to India ink microscopy and antigen detection.

#### 1. Specimen Collection
*   **[[Cerebrospinal fluid]] (CSF)** (most common for meningitis).
*   Sputum, [[blood]], urine, or skin scrapings.

#### 2. Microscopy
*   **India Ink Preparation:** A classic negative staining technique. The yeast cells are visible as round, budding structures surrounded by a large, clear, refractile halo (the polysaccharide capsule) which pushes away the dark ink particles.
*   **Gram Stain:** Shows gram-positive (purple) budding yeast cells, though the capsule does not take up the stain.
*   **Histopathology:** Mucicarmine stain or Alcian blue specifically stains the capsule; Methenamine silver or PAS stains the yeast cell wall.

#### 3. Culture
*   **Sabouraud Dextrose Agar (SDA):** Grows as creamy white, mucoid (due to the capsule) colonies at 37°C within a few days.
*   **Selective Media (Bird seed agar or Niger seed agar):** Highly specific. The yeast produces characteristic brown-to-black colonies due to melanin synthesis by phenyl oxidase.

#### 4. Antigen Detection
*   **Latex Agglutination Test (LAT):** Detects the cryptococcal capsular antigen in Organization Of Nervous System or serum. It is highly sensitive (>95%), rapid, and specific. It has largely replaced the India ink test for definitive rapid diagnosis.

#### 5. Biochemical Tests
*   **Urease Test:** Rapidly positive.

> **Mnemonic for Urease-Positive Organisms:**
> **PUNCH**
> **P**roteus
> **U**reaplasma
> **N**ocardia
> **C**ryptococcus
> **H**elicobacter pylori

### Treatment and Management

The therapeutic regimen depends on the anatomical site involved and the patient's immune status.

| Clinical Scenario | First-Line Treatment | Alternative/Maintenance |
| :--- | :--- | :--- |
| **Mild Pulmonary (Immunocompetent)** | Oral [[Fluconazole]] | Itraconazole |
| **Severe/CNS Involvement (HIV/AIDS)** | **Induction phase (2 weeks):** Intravenous [[Amphotericin\|Liposomal Amphotericin B]] + [[Flucytosine]] | **Maintenance phase:** Lifelong oral Fluconazole to prevent relapse. |
| **Prophylaxis in AIDS** | Prophylactic Fluconazole when CD4+ count < 100 cells/µL. | None |

*Note: Antifungals targeting cell wall synthesis (e.g., Echinocandins) are generally less effective against Cryptococcus.*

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
