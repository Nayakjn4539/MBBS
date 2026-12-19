---
status: pending
tags: []
subject: Biochemistry
topic: Cytoskeleton
up: 39
---
### Intermediate Filaments

Intermediate filaments are rope-like, elongated structural fibers that form a crucial and highly stable component of the cytoskeleton in eukaryotic cells. 

#### Physical Characteristics and Structure
*   **Size:** They have a diameter of approximately 8 to 10 nm, which is functionally and physically "intermediate" between the thinner [[microfilaments]] (about 6 nm) and the thicker [[microtubules]] (about 23 to 25 nm) [i].
*   **Periodicity:** They possess an axial periodicity of 21 nm [i].
*   **Molecular Assembly:** Each individual monomer is an elongated, fibrous molecule containing a central rod domain flanked by an amino-terminal head and a carboxyl-terminal tail. These subunits assemble in a helical manner, grouping into repeating tetrameric units to form stable, rope-like fibrils [i].

> [!warning] Diagram Alert
> structural assembly of intermediate filaments from an individual monomer to a mature rope-like fibril

#### Key Properties and Dynamics
*   **Structural Integrity:** Intermediate filaments act primarily as structural proteins, maintaining cell shape, providing rigidity, and ensuring the mechanical integrity of the cytoskeleton [i].
*   **High Stability:** Unlike microtubules and microfilaments, intermediate filaments are remarkably stable. They do not undergo rapid chemical or physical conformational changes, nor do they exhibit rapid assembly and disassembly [i].
*   **Behavior During Cell Division:** They generally do not disappear during [[mitosis]]. 
    *   *Important Exception:* Nuclear lamins are the only class of intermediate filaments that disassemble during mitosis (triggered by phosphorylation) and reassemble when cell division concludes [i].

#### Classification of Intermediate Filaments
There are 6 distinct types of intermediate filaments, categorized largely by their tissue distribution and amino acid composition:

| Type | Filament Class | Key Proteins Included | Primary Tissue/Cellular Distribution |
| :--- | :--- | :--- | :--- |
| **Type I** | Acidic [[Keratinocytes\|keratin]] | Acidic cytokeratins | Epithelial cells, skin, hair, nails |
| **Type II** | Basic keratin | Basic cytokeratins | Epithelial cells, skin, hair, nails |
| **Type III** | Vimentin-like | [[Clinical Aspects of Neoplasia\|Vimentin]], desmin, glial fibrillary acidic protein (GFAP), peripherin | Mesodermal cells, muscle tissue, astrocytes/glia |
| **Type IV** | Neurofilaments | NF-L (low), NF-M (medium), NF-H (high) | Nerve cells and axons |
| **Type V** | Nuclear lamins | Lamins A, B, and C | Apposed to the inner nuclear membrane / nuclear lamina |
| **Type VI** | Nestin | Nestin | Stem cells, developing nervous system |

*Mnemonic to remember the 6 types of Intermediate Filaments:* 
**"K**ids **K**eep **V**omiting **N**ear **L**arge **N**ests"
*   **K** = Keratin (Acidic - Type I)
*   **K** = Keratin (Basic - Type II)
*   **V** = Vimentin/Desmin/GFAP (Type III)
*   **N** = Neurofilaments (Type IV)
*   **L** = Lamins (Type V)
*   **N** = Nestin (Type VI)

#### Clinical Significance and Pathology

*   **Tumor Identification in Pathology:** 
    *   Because cells retain their original type of intermediate filaments even after malignant transformation, these filaments serve as highly specific [[Mucinous tumours of ovary#Tumor Markers|tumor markers]]. 
    *   Pathologists use immunofluorescent techniques with specific antibodies against various intermediate filaments to determine the cellular origin of dedifferentiated malignant tumors [i].
*   **Epidermolysis Bullosa Simplex:** 
    *   This is a blistering skin disease caused by genetic mutations in the genes encoding either of the two types of keratins (Type I or Type II) [i].
*   **[[Nucleus and Nucleolus|Hutchinson-Gilford Progeria Syndrome]] (Progeria):** 
    *   A rare genetic disorder characterized by premature aging and misshapen nuclei. 
    *   It is caused by mutations in the genes encoding lamin A and lamin C [i]. Patients frequently suffer from severe [[atherosclerosis]] and often die in their teens [i].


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
