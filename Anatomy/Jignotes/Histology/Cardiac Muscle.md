---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 85
---

# Cardiac Muscle

### General Features of Cardiac Muscle
Cardiac muscle is an involuntary, striated muscle tissue found primarily in the myocardium of the [[heart]] and the roots of large blood vessels like the [[aorta]] and [[pulmonary trunk]]. 

*   **Muscle Fibers:** Unlike skeletal muscle, cardiac muscle fibers are short, cylindrical, and exhibit a branching and anastomosing pattern. 
*   **Size:** Each cardiac myocyte typically measures about 50–100 µm (up to 120 µm) in length and 15–30 µm in thickness.
*   **Nucleus:** Each cell usually contains a single, large, oval, and centrally placed [[nucleus]]. Occasionally, binucleate cells can be observed.
*   **Autorhythmicity:** The tissue possesses the inherent ability to contract and relax spontaneously without external nerve stimulation.

> [!warning] Diagram Alert
> Longitudinal and transverse histological section of cardiac muscle showing branching fibers, central nuclei, and intercalated discs

### Microscopic Structure of the Cardiac Myocyte

#### Sarcoplasm and Organelles
*   **Juxtanuclear Region:** The sarcoplasm features a biconical area around the nucleus known as the perinuclear halo (visible on H&E staining). This region is devoid of myofibrils but is densely packed with [[mitochondria]] to meet the high energy demands of the heart.
*   **Pigments and Granules:** The juxtanuclear region also houses the [[Golgi apparatus]], [[glycogen]], and yellowish-brown lipofuscin granules (a "wear and tear" pigment that accumulates with age).
*   **Atrial vs. Ventricular Myocytes:** Myocytes in the atria contain specific atrial granules which store polypeptide hormones like atrial natriuretic factor (ANF) and brain natriuretic factor (BNF). These hormones act on the [[kidneys]] and [[adrenal glands]] to reduce blood pressure by promoting vasodilation and inhibiting sodium reabsorption.

#### Contractile Apparatus
*   **Striations:** Cardiac muscle shows alternate dark (A) and light (I) bands, Z lines, and H bands similar to skeletal muscle, but the cross-striations are less prominent and poorly defined.
*   **Myofibrils:** The fibers accommodate more sarcoplasm and mitochondria between the myofibrils compared to skeletal muscle.
*   **T-tubules and Sarcoplasmic Reticulum:** 
    *   The sarcoplasmic reticulum (SR) is not as well-organized as in skeletal muscle.
    *   T-tubules (extensions of the [[sarcolemma]]) penetrate the myocyte at the level of the Z-lines (one per sarcomere). 
    *   **Diads:** A single T-tubule pairs with a small terminal cistern of the SR to form a "diad" at the Z-line, contrasting with the "triads" seen at A-I junctions in skeletal muscle.

### Intercalated Discs
Intercalated discs are highly specialized cell junctions that connect adjacent cardiac myocytes end-to-end, appearing as dark-staining transverse lines across the muscle fibers on H&E staining. They couple the fibers mechanically and electrically, allowing the heart to function as a physiological syncytium. 

The disc has a step-like arrangement with two main components:
1.  **Transverse Component:** Lies perpendicular to the myofibrils.
    *   ***Fascia adherens:*** The major constituent; anchors actin filaments of the terminal sarcomere and binds adjacent myocytes mechanically.
    *   ***Desmosomes (Maculae adherentes):*** Provide strong mechanical adhesion to prevent cells from pulling apart during vigorous contractions.
2.  **Lateral (Longitudinal) Component:** Lies parallel to the myofibrils.
    *   ***[[Gap junctions]]:*** Provide ionic continuity between cells, allowing rapid spread of action potentials to ensure synchronized rhythmic contraction.

### Purkinje Fibers (Conducting System)
The heart contains specialized conducting cardiac muscle cells called Purkinje fibers.
*   **Structure:** They are larger than standard working cardiac myocytes.
*   **Composition:** They contain abundant perinuclear glycogen and fewer, peripherally placed myofibrils.
*   **Features:** They lack T-tubules and intercalated discs, functioning primarily for rapid electrical conduction rather than forceful contraction.

### Clinical Pathology and Applied Anatomy
*   **Myocardial Infarction (MI):** Damage and necrosis of cardiac muscle cells due to persistent ischemia (lack of blood supply, often from coronary artery blockage). Dead myocytes do not regenerate effectively and are replaced by non-contractile fibrous tissue (scar).
*   **[[Angina Pectoris]]:** Episodes of severe chest pain caused by temporary ischemia of the myocardium.
*   **[[Hypertrophy]]:** In response to increased workload (e.g., hypertension or valvular stenosis), cardiac myocytes undergo hypertrophy (increase in cell size, not number).
*   **Fibrillation:** Uncoordinated, abnormal contraction of the cardiac muscle leading to ineffective pumping.
*   **Brown Atrophy:** An aging-related condition characterized by the heavy accumulation of yellowish-brown lipofuscin pigment inside the myocardial fibers.

### Comparison of Muscle Types
| Characteristic Feature | [[Skeletal Muscle]] | Cardiac Muscle | [[Smooth Muscle]] |
| :--- | :--- | :--- | :--- |
| **Muscle fiber shape** | Very long, unbranched, cylindrical | Small, branched, cylindrical | Small, unbranched, spindle-shaped |
| **Nuclei** | Multinucleated, peripherally placed | Single, centrally placed, oval | Single, centrally placed, elongated |
| **Striations** | Well-defined cross-striations | Poorly defined cross-striations | Absent |
| **Sarcoplasmic reticulum**| Forms triads | Forms diads | Not well organized |
| **T-tubules** | Present at A-I junction | Present at Z lines | Absent |
| **Cell junctions** | Absent | Intercalated discs | Gap junctions |
| **Function** | Voluntary | Involuntary | Involuntary |
| **Innervation** | Motor nerves | Autonomic nerves | Autonomic nerves |
| **Regeneration** | Limited | None (New concept: limited mitosis) | Present |

*Data extracted from Histology of muscle tissue.*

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
