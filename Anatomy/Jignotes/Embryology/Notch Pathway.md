---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 158
---

# Notch Pathway

### Notch Signaling Pathway
#### 1. Core Principles and Components
The Notch signaling pathway is an evolutionarily conserved, highly pleiotropic intercellular signaling mechanism. Unlike pathways that rely on soluble morphogens or growth factors, it is strictly dependent on direct cell-to-cell contact. It is fundamentally responsible for determining cell fate during embryogenesis.

*   **Receptors:** Single-pass transmembrane proteins known as Notch receptors (Notch1, Notch2, Notch3, and Notch4 in mammals).
*   **Ligands:** Transmembrane proteins on adjacent cells, categorised into Jagged ligands (JAG1, JAG2) and Delta-like ligands (DLL1, DLL3, DLL4).
*   **Intracellular Effector:** The functionally active cleaved portion called the Notch Intracellular Domain (NICD).
*   **Nuclear Target:** The CSL transcription factor (also known as CBF1/RBP-J, Suppressor of Hairless, Lag-1).

> [!warning] Diagram Alert
> Cell to cell interaction showing the sending cell with Delta or Jagged ligands binding to the receiving cell Notch receptor, triggering the proteolytic cleavage cascade

#### 2. Mechanism of Action
The pathway operates via a mechanism of regulated intramembrane proteolysis (RIP).

1.  **Ligand Binding:** A Delta-like ligand or Jagged ligand on the "signal-sending" cell binds to a Notch receptor on the "signal-receiving" cell.
2.  **First Cleavage (S2):** Ligand binding creates mechanical tension, exposing a cleavage site on the extracellular domain. An ADAM-family metalloprotease (usually ADAM10 or ADAM17) cleaves the receptor just outside the cell membrane.
3.  **Second Cleavage (S3):** The remaining membrane-tethered fragment is cleaved by the gamma-secretase complex (which contains the catalytic subunit presenilin). This cleavage occurs within the transmembrane domain.
4.  **Nuclear Translocation:** The second cleavage releases the Notch Intracellular Domain (NICD) into the cytoplasm.
5.  **Transcriptional Activation:** NICD translocates to the nucleus, binding to the CSL transcription factor complex. It displaces corepressors and recruits coactivators (such as the Mastermind-like protein), activating target genes like the *Hes* and *Hey* gene families.

> **Mnemonic:**
> **JAG**ged **D**eltas leave a **NOTCH**!
> To get inside: **A**DAM cuts the **A**ir (extracellular), **G**amma cuts the **G**round (membrane), and **N**ICD **C**ontrols **S**ecret **L**ines (binds CSL).

#### 3. Role in Embryology
Notch signaling orchestrates [[cell differentiation]] through mechanisms such as lateral inhibition and boundary formation. 

| Embryological Process | Mechanism & Role of Notch |
| :--- | :--- |
| **Neurogenesis** | Utilizes lateral inhibition. A differentiating neural precursor expresses high levels of Delta, which activates Notch in surrounding cells. High Notch signaling *inhibits* these adjacent cells from differentiating into neurons, maintaining them as neural progenitor cells. |
| **Somitogenesis** | Acts as the "segmentation clock." Oscillating levels of Notch target genes (like *Hes7*) in the presomitic mesoderm interact with gradients of FGF and Wnt to dictate the rhythmic pinching off of somites. |
| **Angiogenesis** | Regulates vascular sprouting. Vascular endothelial growth factor (VEGF) induces tip cells (which sprout). Tip cells express DLL4, which activates Notch in adjacent stalk cells, inhibiting them from also becoming tip cells and ensuring proper capillary branching. |
| **Cardiac Development** | Crucial for the formation of the endocardial cushions, ventricular trabeculation, and the development of the cardiac outflow tract and semilunar valves. |

#### 4. Clinical and Pathological Correlates
Disruptions in the Notch pathway lead to several congenital syndromes and malignancies.

*   **Alagille syndrome:** An autosomal dominant disorder typically caused by mutations in the *JAG1* gene (or occasionally *NOTCH2*). Characterized by a paucity of intrahepatic bile ducts, cardiac defects (e.g., peripheral pulmonary stenosis), skeletal anomalies (butterfly vertebrae), and distinct facial features.
*   **Spondylocostal dysostosis:** Caused by mutations in pathway components like *DLL3*. Results in severe defects in somitogenesis, leading to fused, missing, or abnormally formed ribs and vertebrae.
*   **CADASIL:** (Cerebral Autosomal Dominant Arteriopathy with Subcortical Infarcts and Leukoencephalopathy). Caused by mutations in the *NOTCH3* gene, which is highly expressed in vascular smooth muscle. It leads to adult-onset strokes and dementia.
*   **Oncology:** Gain-of-function mutations in *NOTCH1* are a major driver of T-cell acute lymphoblastic leukemia (T-ALL). In contrast, in some solid tumors (like squamous cell carcinomas), Notch can act as a tumor suppressor.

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
