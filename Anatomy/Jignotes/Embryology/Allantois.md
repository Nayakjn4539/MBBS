---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 181
---

# Allantois

The allantois (or allantoic diverticulum) is a critical extraembryonic membrane and structural precursor in human embryology that plays a major role in the development of the lower urogenital tract and the [[umbilical cord]]. 

#### **Embryological Origin and Timeline**
*   **Appearance:** It appears very early during the 3rd week of intrauterine life (around the 16th to 17th day of development).
*   **Origin:** It arises as a ventral endodermal outpocketing (diverticulum) from the caudal end of the [[yolk sac]], which later becomes the hindgut.
*   **Extension:** It extends directly into the primary mesoderm of the connecting stalk (the precursor to the umbilical cord).
*   **Embryonic Folding:** During the cephalocaudal folding of the embryo, there is a ventral shifting of the allantoic diverticulum, incorporating its proximal portion into the embryonic body.

#### **Development and Fate**
The allantois is divided into proximal and distal parts, each with a distinct developmental destiny:

1.  **Proximal Part (Intraembryonic):**
    *   Remains patent and expands.
    *   Gets incorporated into the apex of the primitive [[urinary bladder]] and the urogenital sinus.
2.  **Distal Part (Extraembryonic):**
    *   Runs through the umbilical cord. 
    *   Undergoes rapid fibrosis and obliteration during late fetal life to form a solid fibrous cord known as the urachus.
3.  **Postnatal Remnant:** 
    *   After birth, the urachus completely degenerates to form the median umbilical ligament, a fibrous cord extending from the apex of the urinary bladder to the [[umbilicus]].

> [!warning] Diagram Alert
> Embryological folding showing the allantoic diverticulum extending from the hindgut into the connecting stalk, and its postnatal transformation into the urachus and median umbilical ligament

#### **Derivatives of the Allantois**
The endodermal lining of the allantois is highly highly prolific and contributes to the epithelial lining of several key urogenital structures:

| Embryological Structure | Adult Epithelial / Glandular Derivatives |
| :--- | :--- |
| **Allantois (Proximal Endoderm)** | Epithelial lining of the urinary bladder |
| | Epithelial lining of the [[vagina]] |
| | Epithelial lining of the [[urethra]] |
| | Secretory cells of the [[prostate gland]] |
| | Secretory cells of the urethral glands |

#### **Functional Significance in Humans**
Although vestigial in terms of waste storage (a primary function in avian and reptilian embryos), the human allantois serves crucial developmental functions:
*   **Vascular Scaffold:** The mesoderm surrounding the allantois provides the framework for the development of the umbilical vessels (two umbilical arteries and one umbilical vein), linking the embryo to the [[placenta]].
*   **Bladder Development:** Guides the morphological apex of the urinary bladder during the partitioning of the cloaca.

#### **Clinical Anatomy and Anomalies**
Failure of the distal allantois to normally fibrose and obliterate leads to urachal anomalies. Because the urachus connects the bladder to the umbilicus, these defects usually present with umbilical symptoms.

*   **Patent Urachus (Urachal Fistula):** 
    *   *Pathology:* Complete failure of the urachus to obliterate, leaving a fully patent tubular connection between the apex of the urinary bladder and the umbilicus. 
    *   *Clinical Presentation:* Leakage or excretion of urine directly from the umbilicus in a neonate.
*   **Urachal Cyst:** 
    *   *Pathology:* Both the umbilical and vesical ends of the urachus close, but a central portion remains patent, forming a fluid-filled, epithelium-lined cyst.
    *   *Clinical Presentation:* Usually asymptomatic unless it becomes infected, presenting as a painful, inflamed mass below the umbilicus.
*   **Urachal Sinus:** 
    *   *Pathology:* The distal (umbilical) end of the urachus remains patent while the proximal end obliterates.
    *   *Clinical Presentation:* Presents as a blind pouch opening at the umbilicus, frequently resulting in a persistent periumbilical discharge and high risk of local infections.

> **Mnemonic for Allantois functions and fate:**
> **A**llantois **A**ssists **A**rteries and **A**pex! 
> *(It guides the umbilical **A**rteries, forms the **A**pex of the bladder, and becomes the median umbilical ligament in **A**dults).*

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
