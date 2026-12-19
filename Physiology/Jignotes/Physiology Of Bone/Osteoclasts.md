---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 944
---

# Osteoclasts

Osteoclasts are large, multinucleated, phagocytic cells responsible for [[bone resorption]] and the mobilization of [[calcium]] and [[phosphate]] from the bone matrix into the extracellular fluid. They play a critical role in [[calcium homeostasis]] and bone remodeling.

#### Origin and Structure
*   **Origin:** Osteoclasts are derived from [[monocytes]] or monocyte-like cells formed in the bone marrow (part of the [[mononuclear phagocyte system]]). 
*   **Morphology:** They are extremely large and can contain up to 50 nuclei.
*   **Key Structural Feature:** When actively resorbing bone, they attach tightly to the bone surface and form a sealed zone. The membrane facing the bone highly invaginates to form a ruffled border consisting of villus-like projections, which greatly increases the surface area for secretion and absorption.

> [!warning] Diagram Alert
> Osteoclast attached to bone surface showing the sealed zone, ruffled border, and secretion of acids and lysosomal enzymes into the resorption pit

#### Mechanism of Bone Resorption
The process of bone resorption by osteoclasts involves the degradation of both the inorganic and organic components of bone:
1.  **Creation of an Acidic Environment:** Osteoclasts secrete acids, notably citric acid and [[Lactic Acid Formation|lactic acid]] (released from [[mitochondria]] and secretory vesicles), across the ruffled border. The high acidity dissolves the inorganic bone minerals, primarily [[hydroxyapatite crystals]], releasing calcium and phosphate into the blood.
2.  **Enzymatic Degradation:** They secrete proteolytic enzymes released from [[lysosomes]]. These enzymes digest the organic matrix of the bone (which is composed of over 90% type I collagen).
3.  **Phagocytosis:** The cells imbibe minute particles of the degraded bone matrix and crystals via [[Phagocytosis|phagocytosis]], further dissolving these particles internally and releasing the end products into the circulation.

> **Mnemonic:** 
> Osteo**C**lasts **C**onsume/Crush bone.
> Osteo**B**lasts **B**uild bone.

#### Regulation of Osteoclast Activity
The activity and differentiation of osteoclasts are tightly regulated by systemic hormones and local paracrine factors, primarily mediated through neighboring [[osteoblasts]].

##### 1. Stimulation (The RANK/RANKL Pathway)
*   **[[Parathyroid hormone]] (PTH):** Interestingly, PTH does *not* bind directly to osteoclasts. Instead, it binds to receptors on osteoblasts.
*   **Receptor activator for nuclear factor κB ligand (RANKL):** In response to PTH or [[vitamin D]] (specifically [[1,25-dihydroxycholecalciferol]]), osteoblasts express RANKL on their cell surface.
*   **Macrophage-colony stimulating factor (M-CSF):** Osteoblasts also secrete M-CSF.
*   **Activation:** RANKL binds to the RANK receptor located on preosteoclasts. Together with M-CSF, this induces the fusion, differentiation, and activation of preosteoclasts into mature, multinucleated osteoclasts.

##### 2. Inhibition
*   **Osteoprotegerin (OPG):** This is a soluble factor produced by osteoblast-lineage cells. It acts as a "decoy receptor" that binds to RANKL, preventing it from interacting with RANK on osteoclasts. The balance between RANKL and OPG dictates the overall rate of bone resorption.
*   **[[Calcitonin]]:** Secreted by the [[parafollicular cells]] (C-cells) of the [[thyroid gland]], calcitonin binds directly to calcitonin receptors present on mature osteoclasts. This causes a rapid, direct inhibition of their resorptive activity.

| Regulator | Source | Action on Osteoclasts | Mechanism |
| :--- | :--- | :--- | :--- |
| **RANKL** | Osteoblasts | Stimulates | Binds to RANK on preosteoclasts, promoting differentiation and fusion. |
| **M-CSF** | Osteoblasts | Stimulates | Supports preosteoclast survival and differentiation. |
| **Osteoprotegerin** | Osteoblasts | Inhibits | Acts as a decoy receptor for RANKL, blocking the RANK-RANKL interaction. |
| **Calcitonin** | Thyroid gland | Inhibits | Binds directly to osteoclasts to rapidly halt bone resorption. |

#### Applied Physiology and Pathophysiology
*   **[[Osteoporosis]]:** A condition where osteoclastic bone resorption outpaces osteoblastic bone deposition, leading to decreased bone density and pathological fractures. It is particularly common in postmenopausal women due to the loss of [[estrogen]], which normally helps restrain osteoclast activity.
*   **Osteitis Fibrosa Cystica:** In severe [[hyperparathyroidism]], excessive PTH leads to massive osteoclast proliferation. Osteoclastic absorption far outstrips deposition, resulting in extensive decalcification and the formation of large, punched-out cystic areas filled with osteoclasts (giant cell "tumors").
*   **[[Paget's Disease of Bone|Paget's disease]]:** Characterized by excessive, uncoordinated osteoclastic bone resorption followed by disorganized bone formation. Therapeutic intervention often involves potent calcitonin preparations (e.g., salmon calcitonin) or drugs that inhibit osteoclasts.
*   **Immobilization:** Lack of mechanical stress (disuse, bed rest, or microgravity) directly stimulates osteoclastic activity while inhibiting osteoblastic activity, resulting in rapid bone loss.

> [!warning] Diagram Alert
> Flowchart demonstrating the RANKL/RANK/OPG pathway showing PTH stimulating Osteoblasts to produce RANKL and M-CSF, which activate Osteoclasts, while OPG blocks the process.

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
