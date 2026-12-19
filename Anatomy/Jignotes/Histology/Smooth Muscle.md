---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 86
---

# Smooth Muscle

### Smooth Muscle (Histology)

Smooth muscle is an involuntary, non-striated muscular tissue widely distributed throughout the body, primarily lining the walls of hollow organs and tubular structures. It is innervated by the [[autonomic nervous system]] (both sympathetic and parasympathetic divisions) and is specialized for slow, prolonged, and sustained contractions without undergoing [[muscle fatigue]].

#### Morphological Features
The microscopic structure of smooth muscle cells (also known as myocytes or muscle fibers) exhibits distinct characteristics compared to skeletal and cardiac muscle:
*   **Cell Shape and Size:** The cells are elongated, spindle-shaped (fusiform) with thick central portions and tapered ends. They vary significantly in size depending on their location, ranging from 15 µm in small [[blood vessels]] to up to 500 µm in the pregnant uterus.
*   **Nucleus:** Each cell is **uninucleated**. The single nucleus is oval-shaped and centrally located in the widest part of the cell. During cellular contraction, the nucleus often assumes a twisted or "corkscrew" appearance. 
*   **Cellular Arrangement:** The cells are densely packed and staggered so that the thick central portion of one cell lies adjacent to the tapered ends of neighboring cells. 

> [!warning] Diagram Alert
> Illustration comparing the longitudinal and transverse microscopic appearance of smooth muscle fibers, highlighting the staggered arrangement and central nuclei

#### Histological Appearance (H&E Staining)
When stained with Hematoxylin and Eosin (H&E), smooth muscle presents differently based on the plane of section:
*   **Longitudinal Section (LS):** The cells appear as tightly packed, parallel spindle shapes. The [[cytoplasm]] (sarcoplasm) is intensely eosinophilic (stained dark pink) due to abundant myofilaments. The nuclei are elongated or cigar-shaped, stained lightly with hematoxylin (violet).
*   **Transverse Section (TS):** The tissue appears as a mosaic of circular profiles of varying diameters. This size variation is due to the plane of section cutting through different parts of the tapered cells. Only the largest circular cross-sections (cutting through the cell's center) will contain a central, round [[nucleus]]. 

#### Ultrastructure (Electron Microscopy)
Under an electron microscope, the lack of cross-striations is explained by the internal organization of the contractile apparatus:
*   **Myofilaments:** Contains thin actin filaments and thick myosin filaments in a ratio of approximately 15:1. Unlike skeletal muscle, these filaments are not arranged in orderly sarcomeres but rather form a loose, obliquely crisscrossing lattice throughout the sarcoplasm. 
*   **Dense Bodies:** Analogous to the Z-lines of skeletal muscle, dense bodies are electron-dense structures scattered throughout the cytoplasm and attached to the inner surface of the [[sarcolemma]] (plasma membrane). They anchor the actin filaments and [[intermediate filaments]]. During contraction, the sliding of actin over myosin pulls on these dense bodies, causing the cell to shorten and twist spherically.
*   **Caveolae:** Smooth muscle lacks a T-tubule system. Instead, the sarcolemma features numerous vesicular invaginations called [[caveolae]]. These structures contain essential ion channels and receptors and regulate calcium release required for contraction.
*   **Cell Junctions:** Adjacent cells are electrically and chemically coupled by [[gap junctions]]. This allows ions and electrical signals to pass rapidly between cells, enabling the muscle bundle to contract synchronously as a physiological syncytium.

#### Extracellular Matrix Production
Unlike skeletal muscle, where connective tissue is produced by fibroblasts, smooth muscle cells synthesize their own extracellular matrix components. Each myocyte is enveloped by a prominent basal lamina and a delicate network of reticular fibers. Smooth muscle cells secrete:
*   Type III collagen (reticular fibers)
*   Type IV collagen (basal lamina)
*   Elastin (forming elastic laminae within the walls of arteries)
*   Proteoglycans and [[glycoproteins]]

#### Anatomical Distribution
Smooth muscle is distributed extensively in various body systems:
*   **Gastrointestinal Tract:** Forms the muscularis mucosae and muscularis externa (facilitating [[peristalsis]]).
*   **Cardiovascular System:** Forms the tunica media of arteries and veins (regulating [[blood pressure]] and flow).
*   **Respiratory Tract:** Lines the walls of the [[trachea]], bronchi, and bronchioles.
*   **Urogenital System:** Found in the walls of the [[ureters]], [[urinary bladder]] (as the detrusor muscle), and [[uterus]] (myometrium).
*   **Integumentary and Ocular Systems:** Forms the arrector pili muscle of hair follicles and the intrinsic muscles of the [[iris]] (sphincter and dilator pupillae).

> **Mnemonic for Smooth Muscle Characteristics:**
> **S** - **S**pindle-shaped cells
> **M** - **M**ononucleated (single central nucleus)
> **O** - **O**rgan lining (viscera & vessels)
> **O** - **O**ut of voluntary control (Autonomic)
> **T** - **T**-tubules absent (has caveolae instead)
> **H** - **H**igh regenerative capacity

#### Specialized Smooth Muscle-Like Cells
Certain cells share structural and functional properties with smooth muscle cells but are located in highly specialized niches:
1.  **Myoepithelial cells:** Stellate-shaped cells located between the glandular epithelium and basal lamina in [[sweat glands]], [[salivary glands]], and mammary glands. They contract to expel secretions.
2.  **Pericytes:** Pluripotent cells wrapping around capillaries and venules that regulate microvascular blood flow and can differentiate into smooth muscle cells or fibroblasts.
3.  **Myofibroblasts:** Appear during wound healing and tissue repair, possessing contractile properties to facilitate wound closure.
4.  **Myoid cells:** Contractile cells surrounding the seminiferous tubules in the [[testis]], aiding in the propulsion of sperm.

#### Applied Anatomy & Clinical Correlation

| Clinical Condition | Description & Histological Basis |
| :--- | :--- |
| **[[Hyperplasia]] and [[Hypertrophy]]** | Smooth muscle cells retain mitotic capacity. In response to physiological demands (e.g., the pregnant uterus), smooth muscle can undergo both hypertrophy (increase in cell size) and hyperplasia (increase in cell number). |
| **[[Regeneration]]** | Smooth muscle has the highest regenerative capacity of all three muscle types. After injury, viable smooth muscle cells undergo [[mitosis]] to replace damaged tissue, assisted by the differentiation of pericytes in blood vessels. |
| **[[Leiomyoma]]** | A common benign tumor of smooth muscle, frequently occurring in the uterus (often referred to clinically as uterine fibroids). |
| **[[Leiomyosarcoma]]** | A rare malignant tumor of smooth muscle. Histologically, it is characterized by highly atypical, spindle-shaped cells with pleomorphic, hyperchromatic nuclei and frequent mitotic figures. |
| **[[Asthma]]** | Pathological spasm/constriction of the smooth muscle in the bronchioles, usually triggered by allergens, leading to airway obstruction. |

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
