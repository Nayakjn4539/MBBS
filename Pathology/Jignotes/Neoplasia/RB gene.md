---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 215
---

# RB gene

### RB gene (Retinoblastoma Gene)

The RB gene is a prototypical tumor suppressor gene located on the long arm of chromosome 13 at locus 13q14. It was the first tumor suppressor gene discovered and is widely recognized as the "governor" of the [[cell cycle]] because it acts as a master brake on cellular proliferation.

#### Normal Function in the Cell Cycle
The RB gene codes for a nuclear transcription protein known as pRB. This DNA-binding protein plays a critical role in regulating the G1/S checkpoint of the cell cycle and controls cellular differentiation. The phosphorylation state of pRB acts as a molecular ON-OFF switch for cell replication. 

**Mechanism of Action:**
1. **Inhibition of Proliferation:** In normal, quiescent cells, pRB exists in an active, **hypophosphorylated state**. In this state, it binds tightly to the E2F transcription factor, forming an inactive complex that prevents the transcription of cell cycle-related genes. This arrests the cell cycle in the G1 phase.
2. **Promotion of Proliferation:** When the cell receives appropriate growth signals, Cyclin D levels increase and bind to CDK4 (forming the Cyclin D-CDK4 complex). This complex phosphorylates pRB into an inactive, **hyperphosphorylated state**. 
3. **Cell Cycle Progression:** Phosphorylation dissociates the pRB-E2F complex, releasing the E2F transcription factor to initiate DNA transcription and allowing the cell to progress from the G1 phase to the S phase.

| Feature | Active State | Inactive State |
| :--- | :--- | :--- |
| **Phosphorylation Status** | Hypophosphorylated | Hyperphosphorylated |
| **Cell Cycle Phase** | Quiescent cells (G0/G1 phase) | Cells passing through G1/S phase |
| **Interaction with E2F** | Tightly bound (Inactive complex) | Dissociated (E2F is released) |
| **Effect on Cell Cycle** | Blocks cell division (Arrest at G1) | Allows DNA replication (Progression to S) |

> [!warning] Diagram Alert
> Flowchart illustrating the G1/S cell cycle checkpoint regulation by the RB gene, showing the transition from the active hypophosphorylated state bound to E2F, to the inactive hyperphosphorylated state via Cyclin D-CDK4 complex

**Mnemonic:** 
**RB** = **R**estricts **B**efore S-phase (Active RB halts the cell cycle before DNA synthesis).

#### Knudson’s Two-Hit Hypothesis
The concept of tumor suppressor gene inactivation was first described for [[retinoblastoma]] by the [[Tumor Suppressor Genes#Knudson's Two-Hit Hypothesis|Knudson's two-hit hypothesis]]. For tumor formation to occur, both alleles (copies) of the RB gene must be mutated or inactivated. 

| Feature | Familial Retinoblastoma | Sporadic Retinoblastoma |
| :--- | :--- | :--- |
| **Frequency** | ~40% of cases | ~60% of cases |
| **First "Hit" (Mutation)** | Inherited via germline (present at birth in all somatic cells) | Acquired somatically |
| **Second "Hit" (Mutation)** | Acquired via somatic mutation (loss of heterozygosity) | Acquired somatically in the same cell |
| **Clinical Presentation** | Often bilateral and multicentric | Unilateral |
| **Risk for other Cancers** | Greatly increased risk (e.g., [[osteosarcoma]]) | Not at increased risk for other cancers |

#### Role in Viral Oncogenesis
Certain oncogenic viruses induce malignant transformation by directly interfering with the RB gene pathway:
*   **[[Human Papilloma Virus|Human papillomavirus]] (HPV):** The E7 viral protein from high-risk HPV types binds to and degrades the pRB protein. This removes the brake on cell proliferation, leading to uncontrolled growth characteristic of [[Carcinoma of Cervix|cervical cancer]] and other anogenital malignancies.

#### Associated Neoplasms
The loss or inactivation of the RB gene is a fundamental step in the development of numerous malignancies. Directly or indirectly, the RB pathway is inactivated in most human cancers.
*   **Retinoblastoma:** An aggressive childhood eye tumor originating from the retina.
*   **Osteosarcoma:** A malignant bone tumor frequently seen in patients with hereditary RB mutations.
*   **Other sarcomas:** Increased risk of various soft tissue sarcomas.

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
