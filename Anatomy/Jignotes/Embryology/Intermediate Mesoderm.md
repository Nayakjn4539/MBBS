---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 171
---

# Intermediate Mesoderm

The intermediate mesoderm is a paired longitudinal strip of [[intraembryonic mesoderm]] that lies exclusively between the [[paraxial mesoderm]] (which forms somites) and the [[lateral plate mesoderm]] (which splits to form the [[intraembryonic coelom]]). Its primary and most critical role during embryogenesis is the formation of the urogenital system (urinary and reproductive systems).

> [!warning] Diagram Alert
> transverse section of the embryonic disc showing the relative positions of paraxial intermediate and lateral plate mesoderm alongside the developing neural tube and notochord

#### Embryological Organization and Location
As the embryo undergoes lateral folding, the relative position and morphology of the intermediate mesoderm undergo distinct changes:
*   **Craniocaudal Extension:** It extends craniocaudally on both sides of the primitive dorsal aorta.
*   **Regional Division:**
    *   *Segmented Portion:* In the cervical and upper thoracic regions, the intermediate mesoderm undergoes segmentation to form bead-like cellular clusters called nephrotomes.
    *   *Unsegmented Portion:* Caudal to the thoracic region, the mesenchyme remains unsegmented and forms a continuous solid mass called the nephrogenic cord.
*   **Urogenital Ridge Formation:** Following embryonic folding, the intermediate mesoderm forms a distinct longitudinal bulging on the posterior abdominal wall, located lateral to the attachment of the dorsal mesentery of the gut. This bulging is termed the urogenital ridge (or nephrogenic cord), which will interact with the overlying coelomic epithelium to sequentially form the [[kidneys]], gonads, and reproductive ducts.

#### Derivatives of the Intermediate Mesoderm

The intermediate mesoderm is the sole precursor for the major parenchymal and connective tissue elements of the genitourinary tract. 

| System | Major Derivatives | Specific Components |
| :--- | :--- | :--- |
| **Urinary System** | Kidneys and [[Ureters]] | Excretory tubules of the metanephros (forming the definitive kidney), mesonephric duct, ureteric bud, and the trigone of the urinary bladder. |
| **Genital System** | Gonads and Genital ducts | Testes and [[Ovaries]] (connective tissue framework and stroma), internal genital ducts. |
| **Associated Tissues** | Smooth muscle and Stroma | Connective tissues, smooth muscle, and vascular stroma of the mesonephric nephrons, metanephric nephrons, and reproductive tracts. |

#### Stages of Kidney Development
The nephrogenic cord derived from the intermediate mesoderm gives rise to three successive sets of excretory organs from cranial to caudal:

1.  **Pronephros:** Formed in the cervical region of the nephrogenic cord. It is non-functional in humans and disappears rapidly.
2.  **Mesonephros:** Develops in the thoracolumbar region. It functions briefly as the primitive kidney before regressing, though its duct (the mesonephric duct or Wolffian duct) persists to form major male genital structures and the ureteric bud.
3.  **Metanephros:** Develops in the sacral region. The excretory tubules of the definitive adult kidney are formed from this metanephric blastema, while the collecting system forms from the ureteric bud.

> [!warning] Diagram Alert
> longitudinal section of the embryo displaying the craniocaudal sequence of the pronephros mesonephros and metanephros developing within the nephrogenic cord

#### Mnemonic for Intermediate Mesoderm Derivatives
To easily remember the fate of this germ layer:
**"I Make KUG"**
*   **I**ntermediate **M**esoderm
*   **K**idneys
*   **U**reters
*   **G**onads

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
