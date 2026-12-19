---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 141
---

# Fallopian Tube Histology

### Gross Anatomical Segments of the Fallopian Tube
The [[Fallopian tube]] (also known as the uterine tube or oviduct) is a paired mucomuscular tube measuring approximately 10–12 cm in length, responsible for conveying the ovum from the [[ovary]] to the uterine cavity. From lateral to medial, it is divided into four distinct anatomical segments:
1. **Infundibulum**: The funnel-shaped lateral end lying adjacent to the ovary, featuring finger-like mucosal projections called fimbriae.
2. **Ampulla**: The longest, most dilated, and thin-walled segment. It is the primary site of [[fertilization]].
3. **Isthmus**: The narrowest, thick-walled segment located adjacent to the uterine wall.
4. **Uterine part** (or **Interstitial part**): The segment that traverses the myometrium of the uterine wall to communicate with the uterine cavity.

**Mnemonic** for the parts of the Fallopian tube (from lateral to medial):
**I** **A**m **I**n **U**tero
*   **I**nfundibulum
*   **A**mpulla
*   **I**sthmus
*   **U**terine (interstitial) part

> [!warning] Diagram Alert
> Transverse section of the Fallopian tube showing the highly folded mucosal lining, the inner circular and outer longitudinal smooth muscle layers, and the outermost serosa

---

### Microscopic Architecture (Histology)
The wall of the Fallopian tube consists of three distinct histological layers from the luminal surface outward: the mucosa, the muscle coat (muscularis), and the serosa. 
*Note: A defining histological feature of the Fallopian tube is the total absence of a muscularis mucosae and a submucosa*.

#### 1. Mucosa
The innermost layer is highly folded into thin, projecting, longitudinal mucosal folds that fill the lumen. These folds are highly branched and complex in the ampulla (giving the lumen an irregular, labyrinthine appearance) and become progressively shorter and less complex towards the isthmus and uterine part. 

*   **Lining Epithelium**: The tube is lined by a simple ciliated columnar epithelium containing two distinct cell populations:
    *   **Ciliated columnar cells**: These cells possess apical cilia that beat continuously toward the [[uterus]], aiding in the propulsion of the ovum or fertilized egg. They are relatively short and become most prominent and numerous during the [[proliferative phase]] of the [[menstrual cycle]] due to estrogenic influence.
    *   **Peg cells** (or **Nonciliated secretory cells**): These are taller, nonciliated cells that bulge into the lumen. They secrete a nutrient-rich fluid that nourishes the spermatogonia, the ovum, and the early embryo. Their secretions also provide the essential microenvironment required for the capacitation of spermatozoa.
*   **Lamina Propria**: The epithelium rests on a highly cellular and vascular loose connective tissue core. 

#### 2. Muscle Coat (Muscularis)
The muscle coat facilitates bidirectional transport: propelling spermatozoa toward the ampulla while moving the ovum or zygote toward the uterus through complex peristaltic contractions. It is composed of two layers of smooth muscle fibers:
*   **Inner circular layer**: A thick layer of circularly arranged smooth muscle cells. This layer is thickest in the isthmus where it acts as a functional sphincter, controlling the delayed passage of the fertilized ovum into the uterus. 
*   **Outer longitudinal layer**: A relatively thinner layer of longitudinally arranged smooth muscle cells.

#### 3. Serosa
The outermost covering of the Fallopian tube consists of a thin layer of connective tissue covered by a mesothelium (a [[simple squamous epithelium]] belonging to the visceral peritoneum of the broad ligament).

---

### Histological Summary of Fallopian Tube Layers

| Layer | Key Features & Tissue Type | Function / Significance |
| :--- | :--- | :--- |
| **Mucosa** | Highly folded lining of simple ciliated columnar epithelium over a vascular lamina propria. Contains ciliated columnar cells and peg cells. | Folds maximize contact for nutrition. Cilia propel the ovum; peg cell secretions nourish gametes and facilitate capacitation. |
| **Muscle Coat** | Inner thick circular layer and outer thin longitudinal layer of smooth muscle fibers. | Peristaltic contractions drive gamete/embryo transport. Thickest at the isthmus. |
| **Serosa** | Thin connective tissue + mesothelium. | Outer protective peritoneal covering. |

---

### Applied Anatomy & Clinical Correlation

*   **Site of Fertilization**: The ampulla of the uterine tube provides the ideal anatomical and secretory microenvironment for fertilization.
*   **[[Ectopic Pregnancy]]** (or **Tubal Pregnancy**): If the fertilized ovum adheres to the tubal mucosa rather than migrating to the uterus, it implants in the tube. This most commonly occurs in the ampulla. The expanding embryo can lead to life-threatening rupture of the Fallopian tube and severe internal hemorrhage. 
*   **[[Salpingitis]]**: Inflammation of the Fallopian tube due to infection. Chronic inflammation can cause mucosal adhesions, destroying the labyrinthine folds and cilia, which represents a major cause of sterility (infertility) due to tubal obstruction.
*   **[[Tubectomy]]**: A surgical method of female sterilization where a segment of the uterine tube is excised or ligated bilaterally, preventing the meeting of the ovum and spermatozoa.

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
