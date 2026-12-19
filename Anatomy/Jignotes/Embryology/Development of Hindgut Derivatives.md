---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 228
---
# Development of Hindgut Derivatives

### Extent and General Features of the Hindgut
The hindgut extends from the termination of the midgut (at the junction of the right two-thirds and left one-third of the [[transverse colon]]) to the cloacal membrane. 
*   **Germ Layer Origin:** The epithelial lining and glands of the hindgut are derived from endoderm. The smooth muscle, connective tissue, and visceral peritoneum are derived from the surrounding splanchnopleuric mesoderm.
*   **Arterial Supply:** The hindgut is exclusively supplied by the [[inferior mesenteric artery]].

> [!warning] Diagram Alert
> Sagittal section of the embryo showing the primitive gut tube, illustrating the demarcation of foregut, midgut, and hindgut, and the termination of the hindgut into the cloaca at the cloacal membrane

### Subdivisions of the Hindgut
The hindgut is embryologically divided into two distinct segments based on the attachment of the allantoic diverticulum.

#### 1. Pre-allantoic Part (Tubular Hindgut)
This segment forms the definitive colonic structures of the gastrointestinal tract:
*   Left one-third of the transverse colon.
*   [[Descending colon]].
*   [[Sigmoid colon]] (or pelvic colon).

#### 2. Post-allantoic Part (Cloaca)
The cloaca is a dilated endodermal chamber at the caudal end of the hindgut, which is initially in contact with the surface ectoderm at the cloacal membrane.
*   **Partitioning:** The mesoderm situated in the angle between the [[allantois]] and the cloaca proliferates to form the urorectal septum.
*   As the urorectal septum grows caudally, it completely divides the cloaca into two parts:
    1.  **Dorsal Part:** Forms the primitive rectum.
    2.  **Ventral Part:** Forms the primitive urogenital sinus.
*   The point where the tip of the urorectal septum contacts and fuses with the cloacal membrane forms the [[perineal body]]. This fusion divides the cloacal membrane into a dorsal anal membrane and a ventral urogenital membrane.

---

### Development of the Rectum and Anal Canal
#### Rectum
*   The upper part of the [[rectum]] develops from the unpartitioned hindgut, whereas the lower part develops from the primitive rectum (the dorsal subdivision of the cloaca). 

#### Anal Canal
The [[anal canal]] has a dual embryonic origin, resulting in differences in its epithelial lining, vascular supply, and nerve supply above and below the pectinate line (anal valves).
*   **Upper Two-Thirds (Upper 15 mm):** Developed from the endoderm of the hindgut (primitive rectum).
*   **Lower One-Third (Lower 15+8 mm):** Developed from an ectodermal invagination known as the proctodeum or anal pit.
*   **Anal Membrane:** Initially separates the endodermal and ectodermal parts. Its eventual rupture establishes continuity with the exterior. The remnant of the anal membrane is represented by the pectinate line (anal valves) in the adult.

**Table: Comparison of Upper and Lower Anal Canal**

| Feature | Upper Anal Canal | Lower Anal Canal |
| :--- | :--- | :--- |
| **Origin** | Hindgut (Endoderm) | Proctodeum (Ectoderm) |
| **Epithelium** | [[Simple columnar epithelium]] | [[Stratified squamous epithelium]] |
| **Arterial Supply** | [[Superior rectal artery]] (branch of IMA) | Inferior rectal artery (branch of Internal Pudendal) |
| **Venous Drainage** | Portal venous system (via superior rectal vein) | Systemic venous system (via inferior rectal vein) |
| **Nerve Supply** | Autonomic nerves (insensitive to pain) | Somatic nerves (highly sensitive to pain) |

---

### Derivatives of the Primitive Urogenital Sinus
The ventral subdivision of the cloaca, the primitive urogenital sinus, is further subdivided into the vesicourethral canal, the pelvic part, and the phallic part.

*   **[[Urinary Bladder]]:** The epithelial lining develops from the upper dilated part of the vesicourethral canal (endoderm). The trigone of urinary bladder, however, is formed by the incorporation of the lower ends of the mesonephric ducts (mesoderm). The surrounding musculature is derived from splanchnopleuric mesoderm. The apex is connected to the [[umbilicus]] via the urachus (fibrosed allantois).
*   **[[Urethra]]:**
    *   *Females:* The entire [[female urethra]] develops from the endoderm of the vesicourethral canal.
    *   *Males:* The upper prostatic urethra develops from the vesicourethral canal. The membranous urethra forms from the pelvic part of the urogenital sinus, and the penile urethra (except the glans) develops from the phallic part of the urogenital sinus.
*   **[[Prostate Gland]]:** The glandular parenchyma develops from multiple endodermal buds arising from the prostatic urethra. The fibromuscular stroma develops from the surrounding [[mesenchyme]].

---

### Mnemonic for Hindgut Derivatives
To remember the major adult structures derived from the Hindgut:
**L**ittle **D**ogs **S**mell **R**eally **U**nique **G**arbage
*   **L**eft 1/3 of Transverse Colon
*   **D**escending Colon
*   **S**igmoid Colon
*   **R**ectum & Upper Anal Canal
*   **U**rinary Bladder (Epithelium)
*   **G**enitourinary tracts (Urethra & Prostate parenchyma)

---

### Developmental Anomalies of the Hindgut
*   **Congenital Megacolon (Hirschsprung's disease):** Results from the failure of [[neural crest cells]] to migrate into the wall of the colon to form the myenteric plexus (Auerbach's plexus). This causes an aganglionic segment lacking peristalsis, leading to massive proximal dilation.
*   **Imperforate Anus:** Arises from the failure of the anal membrane to rupture, or due to varying degrees of stenosis or agenesis of the lower rectum/anal canal.
*   **Urorectal Fistulae:** Abnormalities in the partitioning of the cloaca by the urorectal septum can result in abnormal communications. Examples include rectovesical fistula (between rectum and bladder), rectourethral fistula, and [[rectovaginal fistula]].
*   **Ectopia Vesicae (Bladder Exstrophy):** A severe anomaly where the posterior wall of the urinary bladder is exposed to the outside due to defective closure of the anterior abdominal wall and absence of the anterior bladder wall.

---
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
