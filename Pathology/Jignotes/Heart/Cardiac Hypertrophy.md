---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 390
---

# Cardiac Hypertrophy

Cardiac hypertrophy is defined as an adaptive increase in the size and weight of the myocardium in response to sustained increased mechanical work or trophic signals. Since adult cardiac myocytes are considered permanent cells with little to no capacity for cell division, they adapt to increased stress by undergoing cellular enlargement rather than hyperplasia. 

### Etiology
The primary triggers for the development of cardiac hypertrophy include:
*   **Pressure overload:** Occurs in conditions causing increased resistance to ventricular emptying, such as [[systemic hypertension]] or [[aortic stenosis]].
*   **Volume overload:** Occurs in conditions with increased blood volume within the cardiac chambers, such as valvular regurgitation (incompetence).
*   **Trophic signals:** Induced by the activation of beta-adrenergic receptors and other neurohumoral pathways.

### Pathogenesis and Molecular Mechanisms
The development of hypertrophy involves a complex web of signal transduction pathways and altered gene expression that initially serves to increase the pump function of the heart.

1.  **Sensor Activation:** Mechanical sensors in the cell detect increased workload and mechanical stretch.
2.  **Signal Transduction:** This mechanical stress, along with growth factors (like transforming growth factor-beta and insulin-like growth factor-1) and alpha-adrenergic hormones, activates critical intracellular pathways, notably the phosphoinositide-3-kinase/AKT pathway and downstream signaling of [[G-protein coupled receptors]].
3.  **Transcriptional Activation:** These pathways activate specific [[Cellular Activation#Transcription Factors|transcription factors]] that stimulate the synthesis of cellular proteins. 
    *   *Mnemonic to remember the key cardiac transcription factors:* **M**y **N**ew **G**rowth (stands for **M**EF2, **N**FAT, **G**ATA4).
    *   **GATA4**: A critical transcription factor for proper mammalian cardiac development.
    *   **NFAT** (nuclear factor of activated T cells).
    *   **MEF2** (myocyte enhancer factor 2).
4.  **Gene Expression Alterations:**
    *   **Immediate-early genes:** There is an early induction of genes such as *FOS*, *JUN*, *MYC*, and *EGR1*.
    *   **Fetal gene program:** With prolonged hemodynamic overload, the cardiac myocytes re-express genes usually seen only during fetal cardiac development, including fetal forms of [[myosin]], [[Alveolar-Capillary Membrane|collagen]], and natriuretic peptides like [[atrial natriuretic peptide]] and B-type natriuretic peptide.
5.  **Subcellular Changes:** The cells undergo increased protein synthesis to form additional sarcomeres, and there is a marked increase in the number of [[mitochondria]] to meet the high ATP demand. The myocytes also exhibit increased DNA ploidy (multiple or enlarged nuclei) resulting from DNA replication without actual cell division.

### Patterns of Cardiac Hypertrophy
Depending on the exact nature of the hemodynamic stimulus, the heart undergoes distinct morphological patterns of hypertrophy.

| Feature | Concentric Hypertrophy | Eccentric Hypertrophy |
| :--- | :--- | :--- |
| **Primary Trigger** | Pressure overload (e.g., [[Systemic hypertension\|hypertension]], aortic stenosis). | Volume overload (e.g., valvular regurgitation). |
| **Sarcomere Assembly** | New sarcomeres are assembled in *parallel* to the long axes of the cells. | New sarcomeres are assembled in *series* within existing sarcomeres. |
| **Ventricular Wall Thickness** | Concentric increase in wall thickness. | Wall thickness may be increased, normal, or even less than normal. |
| **Chamber Lumen** | The lumen of the chamber is smaller than usual. | The lumen of the chamber is dilated. |
| **Papillary Muscles** | Papillary muscles and trabeculae carneae are rounded and enlarged. | Papillary muscles and trabeculae carneae appear flattened. |
| **Best Measure of Hypertrophy** | Wall thickness and overall heart weight. | Overall heart weight (rather than wall thickness). |

> [!warning] Diagram Alert
> normal heart cross-section compared to concentric hypertrophy showing thickened walls with a narrow lumen, and eccentric hypertrophy showing a dilated chamber with normal or thinned walls

### Morphology of Hypertrophic Myocardium

#### Gross Features
*   **Increased Weight:** The hypertrophied heart is significantly enlarged and heavy, frequently weighing over 500 grams, and can double or triple the average normal adult weight of ~300-350 grams. 
*   **Wall Thickness:** In left ventricular hypertrophy, the thickness of the left ventricular wall (excluding trabeculae and papillary muscles) exceeds the normal 13 to 15 mm, often reaching 20 mm or more. 

#### Microscopic Features
*   **Cellular Enlargement:** There is a pronounced increase in the transverse diameter and overall size of individual muscle fibers. 
*   **Nuclear Changes:** The nuclei are enlarged, prominent, and vesicular with irregular outlines.
*   **Interstitial Tissue:** While the myocytes are massively enlarged, the adjacent interstitial cells remain small. There is often accompanying perivascular and interstitial fibrosis.
*   **Ischemic Degeneration:** Because the vascular blood supply often becomes inadequate to meet the metabolic demands of the massively enlarged fibers, multiple minute foci of degenerative changes and coagulative necrosis can be seen. 
*   **Ultrastructural Features:** Electron microscopy reveals an increased number of myofilaments, prominent mitochondrial changes, and multiple active [[intercalated discs]].

### Clinical Consequences and Progression
While initially an adaptive response to maintain [[cardiac output]], prolonged hypertrophy ultimately becomes a maladaptive process. 
*   **Myocardial Ischemia:** The thickened myocardium and increased oxygen demand create a state of relative hypoxia, rendering the inner part of the ventricular wall highly susceptible to ischemic injury. This can occur even in the absence of concomitant epicardial coronary artery disease.
*   **Progression to [[Heart Failure]]:** Over time, the compensatory mechanisms fail, leading to functional decompensation, cardiac dilation, and progressive congestive heart failure. 
*   **Arrhythmias:** The structural distortion, cellular hypoxia, and interstitial fibrosis heavily predispose the patient to fatal cardiac arrhythmias and [[sudden cardiac death]].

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
