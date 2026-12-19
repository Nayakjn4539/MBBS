---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 232
---
# Genomic Instability

### Genomic Instability in Neoplasia

Genomic instability is widely recognized as a critical "enabling hallmark" of neoplasia. It refers to the increased tendency of a cell's genome to acquire [[mutations]] due to a breakdown in the normal mechanisms that regulate and repair DNA damage.

Normally, cells are constantly exposed to various exogenous factors (e.g., radiation, chemicals) and endogenous factors (e.g., reactive oxygen species) that cause minor DNA damage. The integrity of the genome is typically maintained by robust DNA repair systems. When these repair systems are defective, the resulting uncorrected mutations are passed down to the cell's progeny, accelerating the accumulation of both driver mutations and passenger mutations required for [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|malignant transformation]].

> [!warning] Diagram Alert
> flowchart showing exogenous and endogenous sources of DNA damage, the specific DNA repair pathways, and the resulting neoplastic syndromes when these pathways fail

### DNA Repair Pathways and Associated Syndromes

Inherited mutations in genes that encode proteins for DNA repair predispose individuals to specific cancers. The major repair pathways and their associated clinical syndromes include:

#### 1. Mismatch Repair (MMR)
The mismatch repair system acts as a "spell checker" to fix erroneous insertions, deletions, and mis-incorporations of bases that can arise during [[DNA replication]].
*   **Associated Syndrome:** Hereditary nonpolyposis colorectal cancer (HNPCC), also widely known as [[Lynch Syndrome|Lynch syndrome]].
*   **Pathogenesis:** A defect in mismatch repair genes leads to the rapid accumulation of genetic errors throughout the genome.
*   **Hallmark Feature:** Microsatellite instability (MSI). Microsatellites are tandem repeats of short DNA sequences found throughout the genome. In normal cells, their length remains constant. In cells with defective MMR, these repeats wildly expand or contract, resulting in MSI.
*   **Associated Malignancies:** Carcinomas of the colon, endometrium, and stomach.

#### 2. Nucleotide Excision Repair (NER)
The nucleotide excision repair pathway is responsible for repairing bulky DNA lesions, most notably pyrimidine dimers caused by exposure to ultraviolet radiation from sunlight.
*   **Associated Syndrome:** [[Xeroderma pigmentosum]].
*   **Pathogenesis:** An inherited defect in the NER system prevents the repair of UV-induced cross-linking of pyrimidine residues.
*   **Associated Malignancies:** Greatly increased risk of skin cancers, including [[squamous cell carcinoma]], [[basal cell carcinoma]], and [[malignant melanoma]].

#### 3. Homologous Recombination Repair
This system is responsible for repairing severe DNA lesions, particularly double-strand DNA breaks.
*   **Associated Syndromes:**
    *   **[[Aplastic Anemia|Fanconi anemia]]:** Characterized by profound hypersensitivity to DNA cross-linking agents and high risk of [[leukemia]].
    *   **Ataxia-telangiectasia:** Caused by a mutation in the *ATM* gene, leading to sensitivity to [[Radiation Carcinogenesis#Ionizing Radiation|ionizing radiation]], neurodegenerative symptoms, and lymphoid malignancies.
    *   **Bloom syndrome:** Due to a defect in the *BLM* gene (encoding a DNA helicase), leading to widespread genomic instability and an increased risk of various cancers.
    *   **Familial Breast and Ovarian Cancer:** Inherited mutations in BRCA1 and BRCA2 genes, which normally function in the homologous recombination repair of double-strand breaks.

> **Mnemonic for Homologous Recombination Repair Defects:**
> **FAB**ulous **BR**easts
> **F**anconi anemia
> **A**taxia-telangiectasia
> **B**loom syndrome
> **BR**CA1 and BRCA2 mutations

### Summary of DNA Repair Defects and Associated Diseases

| DNA Repair Pathway | Defective Condition/Syndrome | Associated Malignancies / Clinical Features |
| :--- | :--- | :--- |
| Mismatch Repair | HNPCC (Lynch syndrome) | [[Colorectal carcinoma]], endometrial carcinoma, microsatellite instability |
| Nucleotide Excision Repair | Xeroderma pigmentosum | Squamous cell carcinoma, basal cell carcinoma, malignant melanoma |
| Homologous Recombination | Fanconi anemia | Bone marrow failure, increased risk of leukemia |
| Homologous Recombination | Ataxia-telangiectasia | Neurological issues, increased risk of [[lymphoma]] and leukemia |
| Homologous Recombination | Bloom syndrome | High risk of diverse carcinomas and [[Leukemia\|leukemias]] |
| Homologous Recombination | Inherited BRCA1 / BRCA2 mutations | Familial [[breast carcinoma]] and ovarian carcinoma |

### Role of Key Genes in Genomic Stability

#### The p53 Gene (TP53)
Often referred to as the "molecular policeman" or "guardian of the genome," the [[p53 protein]] plays a central role in maintaining genomic stability.
*   Normally, if DNA damage occurs, p53 halts the [[cell cycle]] at the G1/S checkpoint to allow time for DNA repair.
*   If the damage is too severe and cannot be repaired, p53 successfully induces [[apoptosis]] (via activation of BAX, disrupting BCL2, and leaking cytochrome C from the mitochondria).
*   Loss of both copies of the *TP53* gene (as seen in [[TP53 gene#Li-Fraumeni Syndrome|Li-Fraumeni syndrome]] or acquired somatic mutations) allows cells with damaged DNA to continuously divide. This acts as a major enabler of genomic instability and drives the cell toward malignant transformation.

### Mutational Load and Clinical Significance

Because of genomic instability, cancers acquire a massive number of mutations. These are generally classified into two groups:
1.  **Driver mutations:** A relatively small number of critical genetic changes that change the function of cancer genes and directly contribute to the development or progression of a cancer.
2.  **Passenger mutations:** Also known as "hitchhiker mutations." These are acquired random mutations that do not change cellular behavior or confer a growth advantage. They are simply a chaotic byproduct of the inherent genomic instability.

**Therapeutic Implication:** 
With the advent of [[next-generation sequencing]] (NGS), clinical laboratories can now assess the total "mutational signature" of a tumor. Tumors with a remarkably high mutational burden due to defects in mismatch repair genes (exhibiting microsatellite instability) are found to be highly responsive to targeted immunotherapy with immune checkpoint inhibitors. The extremely large number of passenger mutations leads to the creation of novel neoantigens, making the tumor highly visible and susceptible to attack by the host's cytotoxic T lymphocytes.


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
