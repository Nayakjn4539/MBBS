---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 974
---


*Please note: While fundamental concepts of this disease (such as its classification as a Type III hypersensitivity, its association with HLA-B27, and the presence of Reiter's cells) are derived directly from the provided sources, detailed clinical manifestations, pathogen specifics, and classic triads have been supplemented with external medical knowledge to provide a complete, exam-ready response. You may want to independently verify the external information.*

# Reactive Arthritis (Reiter's Syndrome)

Reactive arthritis is an autoimmune inflammatory joint disease that develops in response to an infection located elsewhere in the body (sterile inflammation of the joints). It is part of the broader category of [[seronegative spondyloarthropathies]].

### Pathogenesis and Genetics
*   **Immunological Mechanism:** The disease process is characterized by a [[Type III hypersensitivity reaction]] (immune complex-mediated tissue damage). 
*   **Genetic Susceptibility:** There is a very strong association with the HLA-B27 allele, which encodes for a Class I MHC molecule.

> **Mnemonic for Type III Hypersensitivity Reactions:** **SHARP**
> *   **S**erum sickness
> *   **H**enoch-Schonlein Purpura (HSP)
> *   **A**rthus reaction
> *   **R**eactive arthritis
> *   **P**ost-streptococcal glomerulonephritis (PSGN)

### Etiology and Triggering Infections
The condition typically manifests 1 to 4 weeks after a primary infection in the genitourinary (GU) or gastrointestinal (GI) tract. The joint fluid itself is sterile.

| Infection Source | Common Pathogens | Clinical Context |
| :--- | :--- | :--- |
| **Genitourinary (GU)** | [[Chlamydia trachomatis]], [[Neisseria gonorrhoeae]] | Manifests following an episode of nongonococcal urethritis, cervicitis, or postgonococcal arthritis. |
| **Gastrointestinal (GI)** | [[Shigella]], [[Typhoid\|Salmonella]], Yersinia, Campylobacter | Manifests following an episode of infectious [[Epidemiology & control of acute diarrheal disease\|diarrhea]] or dysentery. |

### Clinical Features
The classic presentation follows a well-known triad of symptoms, though not all patients will present with all three simultaneously.

> **Classic Triad Mnemonic:** **"Can't see, can't pee, can't climb a tree"**
> 1.  **Can't see:** [[Conjunctivitis]] or Acute anterior uveitis.
> 2.  **Can't pee:** [[Urethritis]] or Cervicitis.
> 3.  **Can't climb a tree:** Asymmetric oligoarthritis, predominantly affecting the large weight-bearing joints of the lower extremities (knees, ankles).

**Other Extra-articular Manifestations:**
*   **[[Sickle Cell disease|Dactylitis]]:** Diffuse swelling of an entire digit, commonly referred to as "sausage digits".
*   **Enthesitis:** Inflammation at the site of tendon or ligament insertion into bone (e.g., Achilles tendinitis, [[plantar fasciitis]]).
*   **Keratoderma blennorrhagicum:** Vesicular or hyperkeratotic skin lesions typically found on the palms and soles.
*   **Circinate balanitis:** Shallow, painless ulcers on the glans penis.

### Laboratory and Pathological Findings
*   **Synovial Fluid Analysis:** 
    *   The fluid is sterile (negative Gram stain and negative cultures).
    *   Demonstrates an inflammatory exudate with elevated [[Leukocyte Classification#Neutrophils|neutrophils]].
    *   **Pathognomonic finding:** Presence of **Reiter's cells** (which are [[macrophages]] that have phagocytosed one or more viable or dead neutrophils).
*   **Blood Tests:**
    *   Elevated acute phase reactants: [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP) and ESR (ESR).
    *   Positive for HLA-B27 antigen.
    *   Negative for [[Pathology/Jignotes/Bones, Joints, Soft Tissue Tumours/Rheumatoid Arthritis|Rheumatoid factor]] (RF) and Anti-cyclic citrullinated peptide antibody (Anti-CCP), confirming its seronegative status.

> [!warning] Diagram Alert
> A flowchart illustrating the pathogenesis of Reactive Arthritis: starting from the initial mucosal infection (GI or GU), followed by immune complex formation (Type III hypersensitivity), systemic dissemination, and targeting of the joints, eyes, and urethra in an HLA-B27 susceptible individual.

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
