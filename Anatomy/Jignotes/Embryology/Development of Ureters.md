---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 255
---

# Development of Ureters

### Embryological Origin of the Ureters

The [[ureter]] primarily develops from the ureteric bud, which is an embryological outgrowth or diverticulum. 
*   **Source Tissue:** The ureteric bud arises from the lower (caudal) part of the mesonephric duct (also known as the Wolffian duct). 
*   **Derivation:** The exact portion of the ureteric bud that forms the definitive ureter is the segment lying between the renal pelvis and the vesicourethral canal.

> [!warning] Diagram Alert
> stages of the ureteric bud arising from the mesonephric duct, branching into the metanephric blastema, and integrating into the primitive urogenital sinus

### Morphogenetic Process and Development

**1. Shift in Position and Insertion**
*   Initially, the distal end of the developing ureter is connected to the dorsomedial aspect of the mesonephric duct. 
*   As a result of continuous and differential growth of the surrounding tissues, this connection gradually shifts to lie lateral to the mesonephric duct. 
*   **Absorption into the Bladder:** As the lower parts of the mesonephric ducts are progressively absorbed into the posterior wall of the primitive urogenital sinus (which eventually forms the trigone of the urinary bladder), the [[ureters]] come to open directly and separately into the urogenital sinus above the openings of the mesonephric ducts.

**2. Lumen Obliteration and Recanalization**
*   The wall of the early ureter is initially highly permeable. 
*   During early development, the lumen of the ureter completely obliterates. 
*   Subsequently, the solid cord of cells undergoes **recanalization**, a process that begins in the intermediate portions of the ureter and proceeds both cranially and caudally. This recanalization reflects the rapid elongation of the ureter as the embryo grows.

**3. Muscular Differentiation**
*   The differentiation of smooth muscle cells in the wall of the ureter occurs progressively in a distal-to-proximal direction. 
*   It begins at the ureterovesical junction and extends upwards toward the ureteropelvic junction.

### Molecular Regulation

The proper development and insertion of the ureters rely on complex epithelial-mesenchymal interactions and signaling molecules:
*   **Retinoic acid** is strictly required for the correct insertion of the ureter into the urogenital sinus.
*   **Glial-derived neurotrophic factor (GDNF)** and **hepatocyte growth factor (HGF)** are produced by the surrounding mesenchyme to stimulate the growth and branching of the ureteric bud.
*   **Transcription factor WT1** regulates the production of these growth factors, making the mesenchyme responsive to induction by the ureteric bud epithelium.

### Formation of Anatomical Constrictions

During the 5th and 9th months of intrauterine life, two fusiform enlargements appear at the lumbar and pelvic levels of the ureter. Because of these alternating enlargements, three normal anatomical constrictions are formed along the course of the ureter:
1.  **Proximal Constriction:** At the pelviureteric junction (PUJ).
2.  **Middle Constriction:** Where it crosses the [[pelvic brim]].
3.  **Distal Constriction:** At its termination/entry into the [[urinary bladder]] (the ureterovesical junction).

*Mnemonic for common sites of ureteric constrictions where a ureteric calculus (stone) might lodge:* **PUV**
**P**elviureteric junction
**U**nder the pelvic brim (crossing the iliac vessels)
**V**esicoureteric junction

### Congenital Anomalies of the Ureter

Defects in the development of the ureteric bud can lead to several distinct congenital anomalies:

*   **Duplex Ureter (Duplication):** The ureter may be partially or completely duplicated. This occurs when a single ureteric bud divides prematurely into two (partial duplication), or when two separate ureteric buds arise from the mesonephric duct (complete duplication). 
*   **Ectopic Ureter:** An abnormally positioned ureter that opens at a site other than the lateral angles of the bladder trigone. In cases of complete duplication, the ectopic (usually longer) ureter originating from the upper pole of the kidney inserts more caudally and medially than the normal one (often following the *Weigert-Meyer rule*).
*   **Ureterocele:** A cystic dilatation of the lower, intravesical end of the ureter, causing a ballooning effect inside the urinary bladder.
*   **Preureteric Vena Cava (Retrocaval Ureter):** A rare anomaly where the ureter hooks around the left side (posteriorly) of the [[inferior vena cava]]. Although this affects the ureter (causing kinking and obstruction), the primary embryological defect is actually the abnormal persistence of the subcardinal vein forming the infrarenal inferior vena cava instead of the supracardinal vein.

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
