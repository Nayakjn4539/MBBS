---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 612
---

# Adenoviral Conjunctivitis

#### Virology of the Causative Agent
*   **Virus:** [[Adenovirus]]
*   **Family:** Adenoviridae
*   **Genome:** Non-enveloped, double-stranded DNA (dsDNA) virus. 
*   **Morphology:** Icosahedral capsid equipped with characteristic projecting glycoprotein fibers (spikes) that serve as the primary viral attachment proteins. 

> [!warning] Diagram Alert
> schematic drawing of the icosahedral structure of adenovirus highlighting the protruding glycoprotein fibers and the double stranded dna genome core

#### Major Clinical Syndromes
Adenovirus is a leading cause of viral conjunctivitis (colloquially known as "pink eye"). Unlike the thick, purulent discharge classically associated with [[Hyperacute bacterial Conjunctivitis#Bacterial Conjunctivitis|bacterial conjunctivitis]], adenoviral infections typically present with a watery or mucoid discharge.

**1. Pharyngoconjunctival Fever (PCF)**
*   **Common Serotypes:** Serotypes 3 and 7.
*   **Target Population:** Primarily affects school-aged children and occurs in outbreaks at summer camps.
*   **Transmission Site:** Often associated with inadequately chlorinated swimming pools (frequently referred to as "swimming pool conjunctivitis").
*   **Classic Clinical Triad:** 
    1. High [[fever]]
    2. Pharyngitis (sore throat with hyperemic mucosa)
    3. [[Follicular conjunctivitis]] (often bilateral, marked by lymphoid follicles on the conjunctiva)

**2. Epidemic Keratoconjunctivitis (EKC)**
*   **Common Serotypes:** Serotypes 8, 19, and 37.
*   **Characteristics:** An aggressive, highly contagious form of keratoconjunctivitis that can occur in widespread epidemics. 
*   **Pathogenesis:** Involves both the conjunctiva and the [[cornea]].
*   **Clinical Features:**
    *   Severe foreign body sensation, photophobia, and blurry vision.
    *   Development of subepithelial corneal infiltrates (immune-mediated opacities) that may persist and impair vision for months.
    *   Preauricular lymphadenopathy is a highly characteristic physical exam finding.

> **Mnemonic for EKC Serotypes:**
> To remember the main serotypes causing Epidemic Keratoconjunctivitis (8, 19, 37):
> **E**ight, **K**-nineteen (19), **C**hirty-seven (37) 
> *(E = 8, K = 19, C = 37)*

#### Pathogenesis and Transmission
*   **Transmission Routes:**
    *   Direct contact with infected eye secretions.
    *   Respiratory droplets.
    *   Contaminated fomites (e.g., shared towels, contaminated ophthalmic instruments like tonometers).
*   **Cellular Effect:** The virus enters the host cells via [[receptor-mediated endocytosis]], replicates locally in the nucleus of the mucosal epithelium, and causes a direct lytic infection resulting in tissue inflammation.

#### Laboratory Diagnosis
Diagnosis is predominantly clinical, though laboratory confirmation is highly valuable during institutional outbreaks or atypical presentations.

| Diagnostic Modality | Description |
| :--- | :--- |
| **Direct Antigen Detection** | Rapid detection of viral antigens from conjunctival swabs via [[enzyme-linked immunosorbent assay]] (ELISA). |
| **Molecular Methods** | [[Molecular Diagnostics\|Polymerase chain reaction]] (PCR) detects viral DNA. This is the gold standard, offering the highest sensitivity and specificity. |
| **Viral Culture** | Organisms can be cultivated in human cell lines (e.g., HeLa cells). Positive cultures display a classic cytopathic effect characterized by cellular rounding and granular clumping. |
| **Cytology** | Giemsa stain of conjunctival scrapings typically demonstrates a predominance of [[lymphocytes]] and [[monocytes]], lacking the massive neutrophil influx seen in bacterial infections. |

> [!warning] Diagram Alert
> flowchart demonstrating the diagnostic algorithm to differentiate viral conjunctivitis from bacterial conjunctivitis based on clinical signs and rapid antigen testing

#### Treatment and Prevention
*   **Treatment:**
    *   The disease is typically self-limiting and resolves within 1 to 3 weeks.
    *   Management is primarily supportive, utilizing artificial tears and cold compresses to relieve symptomatic discomfort.
    *   *Note:* There are no specific antiviral drugs approved for typical [[adenovirus infections]]. Topical [[glucocorticoids]] may be prescribed carefully by an ophthalmologist in severe EKC to reduce debilitating corneal scarring, though their use is controversial.
    *   Antibiotics are completely ineffective against viruses and should be withheld unless a secondary bacterial infection is confirmed.
*   **Prevention:**
    *   Strict [[hand hygiene]] and isolation precautions for infected individuals to prevent community spread.
    *   Rigorous high-level disinfection of ophthalmic instruments to prevent healthcare-associated outbreaks.
    *   Proper maintenance and chlorination of public swimming pools.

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
