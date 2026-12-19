---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 948
---

# Bone Resorption

### Physiology of Bone Resorption

Bone resorption is the highly coordinated physiological process by which the mineralized matrix of bone tissue is broken down, resulting in the release of [[calcium]] and [[phosphate]] into the bloodstream. This process is essential for regulating overall [[calcium homeostasis]] and for the continuous remodeling of the skeleton.

#### The Osteoclast: The Primary Resorptive Cell
The osteoclast is the principal cell responsible for bone resorption. 
*   **Origin & Structure:** They are large, phagocytic, multinucleated cells (containing up to 50 nuclei) derived from the monocyte/macrophage lineage formed in the bone marrow.
*   **Location:** They typically act on less than 1% of the bone surfaces in an adult at any given time.
*   **Morphology:** The perimeter of the osteoclast membrane adheres tightly to the bone, sealing off the area of contact. Within this sealed zone, the cell forms a highly invaginated membrane known as the ruffled border.

> [!warning] Diagram Alert
> Illustration of an osteoclast with a ruffled border attached to bone matrix showing the secretion of acids and lysosomal enzymes into the resorptive pit

> **Mnemonic:** 
> Osteo**B**lasts **B**uild bone. 
> Osteo**C**lasts **C**onsume (or **C**runch) bone.

#### Mechanism of Bone Resorption
The actual dissolution of bone occurs in the isolated microenvironment created beneath the osteoclast. The process involves the following sequential actions:
1.  **Acid Secretion:** [[Osteoclasts]] secrete various acids (such as citric acid, [[Lactic Acid Formation|lactic acid]], and [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]]) from their [[mitochondria]] and secretory vesicles. This creates an acidic environment that enhances the solubility of bone minerals and causes the dissolution of bone salts (e.g., [[hydroxyapatite crystals]]).
2.  **Enzyme Secretion:** The ruffled border secretes proteolytic enzymes (derived from [[lysosomes]]) that degrade the organic matrix (predominantly type I collagen) of the bone.
3.  **Phagocytosis:** The osteoclasts imbibe minute particles of bone matrix and crystals by [[Phagocytosis|phagocytosis]], further dissolving these particles internally and releasing the resulting calcium and phosphate into the [[blood]].

#### Molecular Regulation of Osteoclastogenesis (The RANK/RANKL/OPG Pathway)
The differentiation and activation of osteoclasts are strictly regulated by adjacent [[osteoblasts]] and osteoblast-lineage cells. 

| Molecule | Source | Function |
| :--- | :--- | :--- |
| **M-CSF** (Macrophage-colony stimulating factor) | Osteoblasts | Binds to receptors on preosteoclasts, promoting their survival and early differentiation. |
| **RANKL** (Receptor activator for nuclear factor kappa B ligand) | Osteoblasts | Displayed on the surface of osteoblasts; binds to RANK on preosteoclasts to induce osteoclastogenesis (fusion into mature osteoclasts). |
| **RANK** | Preosteoclasts & Osteoclasts | The receptor that, when activated by RANKL, drives the differentiation and resorptive activity of the osteoclast. |
| **OPG** (Osteoprotegerin) | Osteoblasts | A soluble factor that acts as a "decoy receptor" for RANKL. By binding RANKL, it prevents the RANK/RANKL interaction, thereby **inhibiting** bone resorption. |

*Note: The balance between RANKL and OPG expression by osteoblasts ultimately determines the rate and extent of bone resorption.*

> [!warning] Diagram Alert
> Flowchart of the RANKL RANK OPG system showing the interaction between osteoblasts and osteoclasts and the modulatory effect of parathyroid hormone

#### Hormonal Regulation of Bone Resorption

**1. [[Parathyroid Hormone]] (PTH)**
*   **Direct action via Osteoblasts:** PTH does not bind directly to osteoclasts. Instead, it binds to receptors on osteoblasts, causing them to increase the expression of RANKL and M-CSF, while simultaneously decreasing the production of OPG. This shifts the balance heavily toward osteoclast differentiation and maturation, increasing bone resorption.
*   **Rapid Phase (Osteolysis):** Before new osteoclasts can be formed, high levels of PTH can cause rapid mobilization of calcium from the bone matrix within minutes. This is mediated by an interconnected network of [[osteocytes]] and surface osteoblasts (the osteocytic membrane system), which pump calcium from the bone fluid into the [[extracellular fluid]].

**2. [[Calcitonin]]**
*   Secreted by the [[parafollicular cells]] (C-cells) of the [[thyroid gland]] in response to elevated serum calcium.
*   The calcitonin receptor is expressed directly on osteoclasts.
*   Calcitonin acts rapidly and directly to inhibit bone resorption, protecting against excessive loss of bone mass.

> **Mnemonic:** Calci**tonin** **tones** down blood calcium (by stopping osteoclasts).

**3. [[1,25-Dihydroxycholecalciferol]] ([[Vitamin D]])**
*   While its primary role is to increase intestinal calcium absorption, it also facilitates PTH-mediated bone resorption.

#### Clinical and Applied Physiology

*   **[[Osteoporosis]]:** A condition where the rate of bone resorption significantly outpaces bone deposition, leading to decreased bone density and increased fracture risk. It is commonly treated with [[bisphosphonates]]. Newer biological drugs mimic the action of OPG by blocking RANKL, thus halting osteoclast-mediated bone loss.
*   **[[Paget's Disease of Bone|Paget's disease]]:** Characterized by excessive, disorganized osteoclastic bone resorption. Potent forms of calcitonin (e.g., salmon calcitonin) are utilized therapeutically as antiresorptive agents for this disease.
*   **Immobilization/Disuse Atrophy:** Lack of physical stress (e.g., bed rest, spinal cord injury, or microgravity in space) stimulates osteoclastic activity. This leads to profound bone loss, releasing large amounts of calcium into the blood and predisposing patients to [[hypercalcemia]], hypercalciuria, and calcium stones in the urinary tract.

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
