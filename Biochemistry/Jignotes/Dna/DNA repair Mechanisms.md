---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 729
---
# DNA repair Mechanisms

### [[DNA repair Mechanisms|DNA Damage]] and Sources
Cellular deoxyribonucleic acid (DNA) is constantly subjected to structural alterations. To maintain genomic integrity, organisms have evolved elaborate DNA repair mechanisms. Unrepaired DNA damage can lead to mutations, which may result in cell death or unchecked proliferation, eventually causing [[Molecualr Basis of Cancer|cancer]]. 

**Types of DNA Damage:**
*   **Single-base alterations:** Deamination (e.g., cytosine to uracil), alkylation, or oxidative damage.
*   **Two-base alterations:** Pyrimidine dimers (thymine dimers) caused by UV light radiation.
*   **Chain breaks:** Single-strand breaks or double-strand breaks caused by ionizing radiation (X-rays) or free radicals.
*   **Cross-linkages:** Intrastrand or interstrand cross-links caused by chemical agents.

---

### Major DNA Repair Mechanisms

#### 1. Mismatch Repair (MMR)
This system corrects copying errors (mismatched bases) that escape the proofreading activity of [[DNA polymerase]] during replication. 
*   **Mechanism in Prokaryotes:** 
    *   Mismatch repair is directed by the methylation status of the DNA.
    *   Shortly after replication, the parental DNA strand is methylated at specific GATC sequences, while the newly synthesized daughter strand remains unmethylated (hemimethylated state). 
    *   Mut proteins (MutS, MutL, MutH) recognize the mismatch and identify the unmethylated daughter strand. 
    *   An endonuclease nicks the defective strand, and an exonuclease removes the mismatched segment.
    *   The gap is filled by DNA polymerase III and sealed by DNA ligase.
*   **Mechanism in Eukaryotes:** Operates similarly using homologous proteins (e.g., MSH and MLH proteins) but strand identification does not rely on methylation.
*   **Associated Disease:** Defects in human MMR genes lead to Hereditary Nonpolyposis Colon Cancer (HNPCC), also known as [[Lynch Syndrome|Lynch syndrome]].

#### 2. [[Base Excision Repair]] (BER)
Repairs DNA damage involving spontaneous alteration of a single base, such as the deamination of cytosine to uracil or adenine to hypoxanthine.
*   **Mechanism:**
    1.  **Recognition and Removal:** A specific DNA glycosylase recognizes the abnormal base and hydrolytically cleaves the N-glycosidic bond, leaving an apurinic or apyrimidinic site (an AP site) without disrupting the sugar-phosphate backbone.
    2.  **Incision:** An AP endonuclease recognizes the missing base and cuts the DNA backbone 5' to the AP site.
    3.  **Excision:** A deoxyribose phosphate lyase removes the remaining base-free sugar-phosphate residue.
    4.  **Resynthesis:** DNA polymerase I (in prokaryotes) or DNA polymerase $\beta$ (in eukaryotes) fills the gap.
    5.  **Ligation:** DNA ligase seals the final nick.

*Mnemonic for BER steps: **GAP-L*** 
*   **G**lycosylase (removes base)
*   **A**P endonuclease (cuts backbone)
*   **P**olymerase (adds new nucleotide)
*   **L**igase (seals the nick)

#### 3. [[Nucleotide Excision Repair]] (NER)
This system is responsible for removing bulky DNA lesions that distort the double helix, most notably pyrimidine dimers (thymine dimers) caused by UV light exposure.
*   **Mechanism:**
    *   Specific proteins recognize the bulky lesion.
    *   A specialized excinuclease (excision nuclease) makes endonucleolytic cuts on both the 5' and 3' sides of the damaged lesion.
    *   A short oligonucleotide containing the dimer (about 27-29 nucleotides in humans) is removed.
    *   The gap is filled by DNA polymerase (DNA pol $\delta$ or $\epsilon$ in humans) and the nick is sealed by DNA ligase.
*   **Associated Disease:** [[Xeroderma Pigmentosum]] (XP). Patients have a genetic defect in NER enzymes, leading to extreme UV sensitivity, dry keratosis, and a high risk of squamous cell and basal cell carcinomas.

> [!warning] Diagram Alert
> mechanism of nucleotide excision repair showing excinuclease cutting the damaged DNA strand followed by polymerase filling the gap and ligase sealing it

#### 4. Double-Strand Break Repair
Double-strand breaks (DSBs) are highly dangerous lesions caused by ionizing radiation, chemotherapeutic agents, or free radicals. If left unrepaired, they lead to chromosomal translocations or cell death. There are two main pathways:
*   **Non-homologous End Joining (NHEJ):** 
    *   The broken DNA ends are aligned and directly ligated back together.
    *   Does not require a homologous template, making it an error-prone process.
    *   Major mechanism in mammals; occurs primarily in the G0/G1 phase of the cell cycle.
    *   **Associated Disease:** Defects can cause [[Severe Combined Immunodeficiency]] (SCID).
*   **Homologous Recombination (HR):**
    *   Uses the undamaged sister chromatid as a template to accurately repair the break.
    *   Error-free mechanism; occurs predominantly during the S and G2/M phases of the cell cycle.
    *   **Associated Diseases:** Defects are seen in Breast Cancer Susceptibility (mutations in BRCA1/BRCA2) and Bloom's Syndrome.

#### 5. Direct Repair
Some types of DNA damage can be repaired by direct reversal of the chemical modification without removing any nucleotides:
*   **Photoreactivation:** Repairs UV-induced pyrimidine dimers via a light-activated enzyme called photolyase. *Note: This mechanism is present in bacteria and yeast but absent in placental mammals (including humans)*.
*   **Direct Demethylation:** Repairs inappropriately methylated bases (e.g., O6-methylguanine) using O6-methylguanine-DNA methyltransferase (MGMT). The enzyme transfers the methyl group to its own cysteine residue, permanently inactivating itself in the process (a "suicide enzyme").

---

### Summary of DNA Repair Defects and Associated Diseases

| **Repair Mechanism** | **Type of Damage Repaired** | **Associated Inherited Disease** | **Major Clinical Features** |
| :--- | :--- | :--- | :--- |
| **Nucleotide Excision Repair** | Bulky adducts, Pyrimidine dimers (UV damage) | Xeroderma Pigmentosum | Cutaneous photosensitivity, extreme risk of skin cancers. |
| **Nucleotide Excision Repair** | Transcription-coupled repair defects | Cockayne Syndrome | Premature aging, neurological defects, stunted growth. |
| **Mismatch Repair** | Replication errors (mismatches, insertions, deletions) | Hereditary Nonpolyposis Colorectal Cancer (Lynch syndrome) | High susceptibility to colon and other cancers. |
| **Base Excision Repair** | Abnormal bases, spontaneous deamination | MUTYH-associated polyposis | Increased risk of colorectal polyps and cancer. |
| **Homologous Recombination** | Double-strand breaks | Bloom's Syndrome, Breast Cancer Susceptibility (BRCA) | Chromosomal instability, high cancer frequency, photosensitivity. |
| **Homologous Recombination / ATM signaling** | Double-strand breaks | [[Ataxia Telangiectasia]] | Progressive cerebellar ataxia, immunodeficiency, sensitivity to X-rays. |
| **Non-homologous End Joining** | Double-strand breaks | Severe Combined Immunodeficiency (SCID) | Defective V(D)J recombination, absent T and B cell function. |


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
