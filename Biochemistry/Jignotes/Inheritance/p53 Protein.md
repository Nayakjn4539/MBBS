---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 770
---

# p53 Protein

### p53 Protein: The Guardian of the Genome

The p53 protein is a 53 kDa transcription factor and the product of a classic tumor suppressor gene. It plays a critical role in maintaining genetic stability by regulating the [[cell cycle]], inducing [[apoptosis]], and facilitating DNA repair. 

#### Genetics and Inheritance
*   **Gene Location:** The gene encoding the p53 protein (TP53) is located on the short arm of Chromosome 17 (17p13).
*   **Inheritance Pattern:** While most p53 mutations are acquired (somatic mutations), inherited (germline mutations) of the p53 gene follow an **autosomal dominant** pattern of inheritance.
*   **Two-Hit Hypothesis:** Like other tumor suppressors, p53 requires both alleles to be inactivated for a complete loss of function. In inherited syndromes, the first "hit" is inherited, and the second "hit" occurs somatically, rapidly accelerating carcinogenesis.

#### Mechanism of Action and Cellular Functions
Normally, p53 protein is kept at low levels in the cell. When the cell is exposed to cellular stress or DNA damage (e.g., UV light, radiation, chemical mutagens), p53 is activated and stabilized.

> [!warning] Diagram Alert
> flowchart showing p53 activation by DNA damage leading to either cell cycle arrest and DNA repair, or apoptosis if the damage is irreparable

1.  **Cell Cycle Arrest:** p53 halts the cell cycle at the G1/S checkpoint to prevent the replication of damaged DNA. It achieves this by activating the transcription of **p21**, an inhibitor of cyclin-dependent kinases (CDKs).
2.  **DNA Repair:** While the cell cycle is arrested, p53 stimulates the transcription of genes involved in [[nucleotide excision repair]] and other DNA repair mechanisms.
3.  **Apoptosis (Programmed Cell Death):** If the DNA damage is too severe to be repaired, p53 triggers cell death to prevent the propagation of malignant cells. It does this by activating pro-apoptotic proteins (like Bax and Bak) and inhibiting anti-apoptotic proteins (like Bcl-2), eventually releasing [[cytochrome c]] from the mitochondria and triggering the caspase cascade.

#### Regulation of p53
| Regulator | Mechanism of Action | Consequence |
| :--- | :--- | :--- |
| **Mdm2 ligase** | Acts as a ubiquitin ligase that binds to p53 and targets it for proteasomal degradation. | Keeps p53 levels low in healthy, unstressed cells. |
| **Phosphorylation** | Kinases phosphorylate the N-terminal end of p53 during stress. | Prevents Mdm2 from binding, stabilizing p53 and allowing it to accumulate. |
| **Intrinsically Disordered Terminus** | The carboxyl terminus of p53 is intrinsically disordered. | Facilitates dynamic binding to various partner proteins and DNA sequences. |

#### Clinical Significance and Pathologies

**1. Sporadic Cancers**
*   Mutations in the p53 gene are the most common genetic alterations in human cancer, found in over 50% of all [[Tumors of Nasal Cavity#Malignant Tumors|malignant tumors]] (e.g., breast, colon, and lung cancers).
*   Most of these are missense mutations in the DNA-binding domain, rendering the p53 protein unable to bind DNA and act as a transcription factor.

**2. Li-Fraumeni Syndrome**
*   A rare, highly penetrant familial cancer syndrome caused by inherited mutations in the TP53 gene.
*   Patients have a dramatically increased risk of developing multiple primary cancers at an unusually young age.

**3. Gene Therapy**
*   Because the loss of p53 is central to many cancers, it is a major target for [[Recombinant DNA technology#Gene Therapy|gene therapy]]. Recombinant viral vectors carrying wild-type p53 genes are currently used in clinical trials, particularly for head and neck cancer and glioblastoma.

#### Mnemonic for Li-Fraumeni Syndrome Cancers
To remember the core cancers associated with the inherited p53 mutation ([[TP53 gene#Li-Fraumeni Syndrome|Li-Fraumeni syndrome]]), use the mnemonic **SBLA**:
*   **S** - [[Clinical Aspects of Neoplasia|Sarcoma]] (Osteosarcoma, soft tissue sarcomas)
*   **B** - [[Breast cancer]]
*   **L** - [[Leukemia]] / [[Lymphoma]]
*   **A** - Adrenal cortical carcinoma / Astrocytoma (Brain tumors)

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
