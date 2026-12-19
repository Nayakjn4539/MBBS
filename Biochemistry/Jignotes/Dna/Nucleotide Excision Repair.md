---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 730
---

# Nucleotide Excision Repair

### Nucleotide Excision Repair (NER)

Nucleotide excision repair (NER) is a highly conserved and critical DNA repair pathway responsible for removing bulky DNA lesions that cause significant distortions to the DNA double helix. Unlike base excision repair, which removes a single damaged base, NER removes a larger oligonucleotide segment containing the structural anomaly.

#### Mechanisms of DNA Damage Addressed by NER
NER is primarily responsible for repairing large structural changes and bulky adducts in the DNA. The most common triggers include:
*   **[[Radiation Carcinogenesis|Ultraviolet (UV) radiation]]:** Induces the covalent joining of adjacent pyrimidines to form pyrimidine dimers (e.g., thymine dimers and 6-4 photoproducts).
*   **Chemical Adducts:** Caused by environmental mutagens and carcinogens, such as benzo(a)pyrene (found in cigarette smoke) and aflatoxin. 
*   **Chemotherapeutic Agents:** Drugs that cause DNA cross-linking, such as [[cisplatin]].

> [!warning] Diagram Alert
> flow chart illustrating the step-by-step mechanism of nucleotide excision repair in both prokaryotic and eukaryotic models

---

### Mechanism of NER in Prokaryotes (*E. coli*)

In bacterial cells, the NER pathway is orchestrated by the uvrABC excinuclease complex (which uniquely catalyzes two specific endonucleolytic cleavages) alongside a helicase, a polymerase, and a ligase. 

1.  **Damage Recognition:** A protein complex composed of UvrA and UvrB (an ATP-dependent DNA helicase) scans the genome. Upon recognizing a bulky lesion, the UvrA dimer dissociates, leaving a tight UvrB-DNA complex.
2.  **Dual Incision:** The UvrC protein binds to UvrB. UvrB executes an endonucleolytic cut at the 5th phosphodiester bond on the 3'-side of the lesion. UvrC subsequently makes an incision at the 8th phosphodiester bond on the 5'-side of the damage. 
3.  **Excision:** The resulting 12-to-13 nucleotide fragment containing the lesion is displaced and removed by UvrD helicase.
4.  **Resynthesis:** The resulting gap is filled by DNA polymerase I, matching the complementary strand.
5.  **Ligation:** Finally, DNA ligase seals the remaining nick to restore DNA continuity.

---

### Mechanism of NER in Eukaryotes (Humans)

The eukaryotic NER system is conceptually identical to the prokaryotic system but involves a much larger suite of around 16 to 30 polypeptides to achieve the dual incision.

1.  **Damage Recognition & Complex Assembly:** The initial recognition of the helix-distorting lesion is performed by XPC (in transcriptionally silent areas) or stalled RNA polymerase II (in actively transcribed genes). XPA is then recruited as a key factor to confirm the damage and assemble the core excision complex.
2.  **Unwinding:** The general transcription factor TFIIH—which contains XPB and XPD subunits with helicase activity—unwinds the region to create a ~25 base-pair bubble. The single-stranded regions are protected by RPA (replication protein A).
3.  **Dual Incision:** 
    *   The XPF/ERCC1 heterodimer executes a cut 22 to 24 nucleotides to the 5'-side of the lesion.
    *   The XPG endonuclease makes a cut 5 nucleotides to the 3'-side of the lesion.
4.  **Excision:** This dual incision releases a larger lesion-containing oligonucleotide spanning 27 to 29 nucleotides.
5.  **Resynthesis:** The gap is filled by DNA polymerase delta or DNA polymerase epsilon, assisted by the sliding clamp protein PCNA (Proliferating cell nuclear antigen).
6.  **Ligation:** The final nick is sealed by DNA ligase I.

#### Comparison of NER Systems

| Feature | Prokaryotes (*E. coli*) | Eukaryotes (Humans) |
| :--- | :--- | :--- |
| **Damage Recognition** | UvrA, UvrB | XPA, XPC |
| **Helicase Unwinding** | UvrB | TFIIH (specifically XPB and XPD) |
| **5' and 3' Endonucleases** | UvrB (3' cut) and UvrC (5' cut) | XPG (3' cut) and XPF/ERCC1 (5' cut) |
| **Size of Excised Fragment** | 12 to 13 nucleotides | 27 to 29 nucleotides |
| **Gap-Filling Polymerase** | DNA polymerase I | DNA polymerase delta or DNA polymerase epsilon |
| **Ligase** | DNA ligase | DNA ligase I |

*Data synthesized from multiple biochemical principles.*

---

### Clinical Correlations and Genetic Disorders

Defects in the genes responsible for the NER pathway lead to severe genomic instability, significantly increasing a patient's risk of malignancy and causing accelerated systemic aging.

#### 1. Xeroderma Pigmentosum (XP)
*   **Pathogenesis:** A rare, autosomal recessive disease caused by defective nucleotide excision repair. Seven different XP genes (XPA through XPG) encode the proteins required for human NER. A mutation in any of these genes cripples the cell's ability to repair UV-induced pyrimidine dimers.
*   **Clinical Presentation:** Patients suffer from extreme photosensitivity, leading to severe blistering on sun-exposed skin. They have a 2000- to 5000-fold increased risk of developing skin cancers (e.g., [[squamous cell carcinoma]], [[basal cell carcinoma]], and [[melanoma]]). Many patients also suffer from progressive neurological abnormalities.
*   **Prognosis:** Death frequently occurs in the first or second decade of life due to extensive skin malignancies. 

#### 2. Cockayne Syndrome
*   **Pathogenesis:** Caused by defects in the specialized sub-pathway known as transcription-coupled NER. Certain XP proteins (such as XPB and XPD) that double as components of TFIIH are mutated.
*   **Clinical Presentation:** Results in stunted growth, premature aging (progeria), [[Somatotropes|intellectual disability]], and severe neurological degeneration. Unlike XP, it is *not* typically associated with heavily increased rates of cancer.

#### 3. Trichothiodystrophy (TTD)
*   **Pathogenesis:** Also arises from mutations in genes tied to the NER pathway (especially the XPD and XPB helicases in the TFIIH complex).
*   **Clinical Presentation:** Hallmarks include sulfur-deficient brittle hair, intellectual impairment, ichthyosis, and developmental delays.

> **Mnemonic for NER machinery:**
> To remember the Prokaryotic NER steps, use **"Uvr-ABC"**:
> **A** assesses the damage (UvrA)
> **B** breaks the 3' side & unwinds (UvrB)
> **C** cuts the 5' side (UvrC)
> **D** dislodges the fragment (UvrD)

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
