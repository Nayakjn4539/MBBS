---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 226
---


# Evasion of Cell Death in Neoplasia

### Overview
The evasion of [[apoptosis]] (regulated or programmed cell death) is a fundamental hallmark of neoplasia. Tumor cells are continuously subjected to intrinsic stresses such as DNA damage, metabolic disturbances, hypoxia, and therapeutic interventions (like [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] or radiation). To survive, proliferate, and achieve immortality, cancer cells must acquire genetic mutations or epigenetic changes that disable apoptotic circuits or reset the balance of regulatory survival factors. 

### Normal Apoptotic Pathways (Brief Review)
Understanding evasion requires a brief outline of the normal cell death pathways, which culminate in the activation of a proteolytic cascade of caspases that destroy the cell without stimulating inflammation.
*   **[[Hemostasis#Extrinsic Pathway|Extrinsic Pathway]] (Death Receptor Pathway):** Triggered by surface death receptors of the tumor necrosis factor (TNF) receptor family, such as FAS, binding to their respective ligands.
*   **[[Hemostasis#Intrinsic Pathway|Intrinsic Pathway]] (Mitochondrial Pathway):** Triggered by intracellular stress (e.g., loss of growth factors, DNA damage). This pathway is primarily regulated by the BCL2 protein family and is the primary arbitrator of life and death in cancer cells.

> [!warning] Diagram Alert
> schematic flowchart showing the intrinsic and extrinsic pathways of apoptosis, highlighting the specific molecular sites where cancer cells execute blockade (e.g., BCL2 overexpression at the mitochondria, p53 mutation blocking BAX activation)

### Mechanisms of Evading Apoptosis
Cancer cells predominantly target the intrinsic pathway to evade cell death. The major mechanisms include:

#### 1. Upregulation of Anti-Apoptotic Proteins
The most common mechanism involves the overexpression of anti-apoptotic members of the BCL2 protein family, which prevent the release of [[cytochrome c]] from the mitochondria.
*   **Prototypic Example:** [[Follicular lymphoma]]. 
*   **Mechanism:** An acquired t(14;18) chromosomal translocation juxtaposes the IGH locus on chromosome 14 with the BCL2 locus on chromosome 18. This leads to constitutive overexpression of the BCL2 protein.
*   **Result:** The neoplastic [[B cells]] are protected from apoptosis, accumulating steadily rather than proliferating rapidly. Unlike normal germinal centers that contain numerous cells undergoing apoptosis, follicular lymphoma is characteristically devoid of apoptotic cells.

#### 2. Inactivation of Pro-Apoptotic Genes
Cancer cells may acquire mutations that silence or degrade pro-apoptotic genes.
*   **Loss of TP53 (p53):** Normally, TP53 induces cell cycle arrest and apoptosis in response to irreparable DNA damage by upregulating pro-apoptotic proteins like BAX. Biallelic loss or mutation of TP53 disables this apoptotic response, allowing survival and expansion of genetically damaged (mutant) cells.
*   **Degradation of BAX:** Some tumors directly disable BAX to prevent mitochondrial membrane permeabilization.

#### 3. Viral Oncogenesis and Apoptosis Evasion
Oncogenic viruses play a significant role in blocking apoptosis in host cells:
*   **[[Human Papilloma Virus|Human Papillomavirus]] (HPV):** High-risk HPV types elaborate the E6 viral protein, which mediates the degradation of both TP53 and the pro-apoptotic gene BAX, thereby inhibiting apoptosis and immortalizing the cell.
*   **[[Epstein-Barr Virus]] (EBV):** In EBV-associated malignancies, the LMP1 viral protein acts similarly to a CD40 receptor and activates BCL2, effectively preventing apoptosis and promoting tumor cell survival.

#### 4. Activation of Survival Signaling Pathways
*   **NF-κB pathway:** Chronic activation of the NF-κB transcription factor rescues cells from apoptosis. This is a common event in the pathogenesis of classic Hodgkin lymphoma and [[multiple myeloma]], where it strongly supports B-cell survival.

### The Role of Autophagy in Neoplasia
[[Autophagy]] ("self-eating") is a survival mechanism allowing a starved cell to digest its own organelles and proteins to provide nutrients and energy during severe stress. Its role in cancer represents a "double-edged sword":
*   **Tumor Suppressive Role:** Several autophagy-promoting genes (e.g., Beclin-1 and certain Atg genes) act as tumor suppressors and are frequently deleted or mutated in cancers.
*   **Tumor Promoting Role:** Alternatively, tumor cells can corrupt and utilize the autophagy pathway to survive in harsh, nutrient-deprived microenvironments or to resist the effects of chemotherapy and targeted treatments. 

### Summary of Apoptosis Regulatory Alterations in Neoplasia

| Genetic Alteration / Factor | Normal Function | Consequence in Cancer | Classic Associated Neoplasm |
| :--- | :--- | :--- | :--- |
| **BCL2 translocation** `t(14;18)` | Anti-apoptotic; stabilizes mitochondrial membrane | Overexpression prevents cytochrome c release | Follicular lymphoma |
| **TP53 mutation** | Tumor suppressor; induces apoptosis upon DNA damage | Fails to activate BAX, allowing mutant cell survival | Most human cancers, [[TP53 gene#Li-Fraumeni Syndrome\|Li-Fraumeni syndrome]] |
| **E6 viral protein** | Viral oncoprotein (HPV) | Degrades p53 and BAX, preventing apoptosis | Cervical carcinoma, Anogenital cancers |
| **LMP1 viral protein** | Viral oncoprotein (EBV) | Activates BCL2 and NF-κB survival pathways | [[Burkitt lymphoma]], [[Hodgkin lymphoma]] |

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
