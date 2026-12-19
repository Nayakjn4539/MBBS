---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 16
---

# Cytoplasm and its organelles

### Overview of the [[Cytoplasm]]

The cytoplasm is the fluid-filled intracellular space bounded by the [[cell membrane]] that surrounds the [[nucleus]]. It is primarily composed of an aqueous gel-like medium called the [[cytosol]], which suspends a diverse array of membrane-bound structures called organelles and a network of filamentous proteins known as the [[cell cytoskeleton]]. 

> [!warning] Diagram Alert
> schematic representation of a eukaryotic cell highlighting the cytoplasm and the spatial arrangement of its major organelles

***

### The Organelles

Mnemonic to remember the major cytoplasmic organelles: 
*“**E**very **G**ood **M**edical **S**tudent **L**ikes **P**hysiology”*
*   **E** = [[Endoplasmic Reticulum]]
*   **G** = [[Golgi Apparatus]]
*   **M** = [[Mitochondria]]
*   **S** = Skeleton (Cell Cytoskeleton)
*   **L** = [[Lysosomes]]
*   **P** = [[Peroxisomes]]

#### 1. Endoplasmic Reticulum (ER)
The endoplasmic reticulum is a highly organized network of anastomosing membranous tubules, vesicles, and flattened sacs called cisternae. Its membrane is continuous with the outer membrane of the nuclear envelope and is intimately connected to the Golgi apparatus. The space inside the tubules is known as the endoplasmic matrix.

It exists in two distinct forms based on the presence or absence of [[ribosomes]]:
*   **Rough Endoplasmic reticulum (Granular ER):** 
    *   *Structure:* Studded with ribosomes (composed of RNA and protein mixes) on its outer cytosolic surface. 
    *   *Function:* Primarily responsible for protein synthesis and the creation of membrane components.
*   **[[Cytoplasm and its organelles|Smooth Endoplasmic Reticulum]] (Agranular ER):** 
    *   *Structure:* Completely lacks ribosomes. 
    *   *Function:* Primarily responsible for lipid synthesis and drug detoxification.

#### 2. Golgi Apparatus
The Golgi apparatus operates in close physical and functional association with the endoplasmic reticulum. 
*   *Structure:* Consists of a stack of four or more flattened, membrane-bound cisternae and vesicular structures. 
*   *Function:* It is highly prominent in secretory cells. Small transport vesicles pinch off from the ER and fuse with the Golgi apparatus, which processes these contents to form mature secretory substances and packages them into secretory vesicles or lysosomes.

#### 3. Mitochondria
Often termed the "powerhouses of the cell," mitochondria are crucial for extracting energy from nutrients. Without them, essential cellular functions would cease. The number of mitochondria varies from less than a hundred to several thousand per cell, depending strictly on the energy requirements of the tissue (e.g., highly active cardiomyocytes contain vastly more than relatively inactive adipocytes).
*   *Structure:* Composed of an outer membrane and an inner membrane. The inner membrane forms numerous infoldings called cristae, which provide a massive surface area for the attachment of oxidative enzymes. The inner cavity is filled with a matrix containing dissolved enzymes necessary for energy extraction. 
*   *Function:* Site of the [[Citric Acid Cycle\|TCA cycle]] (Krebs cycle) and [[Oxidative Phosphorylation\|oxidative phosphorylation]]. Liberated energy is used to synthesize the high-energy molecule [[adenosine triphosphate]] (ATP).
*   *Genetics:* Contain their own strands of [[mitochondrial DNA]], making them capable of self-replication and constant renewal in response to increased cellular energy demands (like in chronically exercised skeletal muscle).

#### 4. Lysosomes vs. Peroxisomes
Both are small, vesicular organelles functioning in cellular cleanup and digestion, but they have distinct origins, enzymatic contents, and targets.

| Feature | Lysosomes | Peroxisomes |
| :--- | :--- | :--- |
| **Origin** | Break off directly from the Golgi apparatus. | Form via self-replication or bud off from the smooth endoplasmic reticulum. |
| **Enzymes** | Contain acid hydrolases (hydrolytic enzymes). | Contain [[oxidases]] and [[catalase]]. |
| **Internal Milieu** | Highly acidic interior (pH ~5) maintained by a H+-ATPase proton pump. | Neutral/basic interior environment. |
| **Key Functions** | Intracellular digestive system. Digest foreign invaders (phagolysosome formation) and recycle own damaged cell parts (autophagosomes). | Oxidases combine O2 with H+ to form highly reactive [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]] (H2O2). Catabolize long-chain [[fatty acids]] and detoxify poisonous substances (e.g., alcohol in liver cells). |
| **Clinical Pathology** | Enzyme deficiencies lead to [[lysosomal storage diseases]] (e.g., [[Tay-Sachs disease]], [[Gaucher disease]], [[Pompe disease]]). | Deficiencies lead to peroxisomal diseases characterized by the accumulation of long-chain fatty acids. |

***

### The Cell Cytoskeleton

The cell cytoskeleton is a dynamic network of fibrillar proteins organized into filaments and tubules that dictates cell shape, provides mechanical support, and drives cellular movement. Precursor proteins are synthesized by cytoplasmic ribosomes and then polymerize to form these structures. 

The primary components of the cell cytoskeleton include:
1.  **[[Microfilaments]]:** Specifically, actin microfilaments frequently concentrate in the outer zone of the cytoplasm (the ectoplasm) to form an elastic support for the cell membrane. In muscle cells, actin and myosin filaments are organized into a specialized contractile machine that forms the physiologic basis of [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
2.  **[[Microtubules]]:** Stiff, tubular structures that provide the primary cytoskeletal framework for several complex organelles. They form the structural core of cilia, nerve axons, and the mitotic spindles necessary for cells undergoing [[mitosis]].
3.  **[[Intermediate filaments]]:** Provide high tensile strength and durability to the cell, aiding in maintaining the overall structural integrity of the tissue.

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
