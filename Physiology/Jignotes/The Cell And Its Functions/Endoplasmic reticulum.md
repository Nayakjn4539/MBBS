---
status: pending
tags: []
subject: Physiology
topic: The Cell And Its Functions
up: 17
---


# Endoplasmic Reticulum (ER)

> [!warning] Diagram Alert
> A structural diagram showing the continuity between the nuclear envelope, the rough endoplasmic reticulum studded with ribosomes, the smooth endoplasmic reticulum, and the formation of transport vesicles traveling to the Golgi apparatus.

### Overview and Structure
The endoplasmic reticulum (ER) is a complex intracellular organelle consisting of an extensive network of anastomosing membranous tubules, vesicles, and flattened cisternae. 
* **Membrane Composition:** The walls of the ER are constructed of lipid bilayer membranes containing large amounts of functional proteins.
* **Endoplasmic Matrix:** The space inside the tubules and vesicles is filled with a watery medium called the endoplasmic matrix, which has a composition distinct from the surrounding [[cytosol]].
* **Nuclear Continuity:** The internal space of the ER is highly interconnected and is structurally continuous with the space between the two membranes of the nuclear envelope.

### Functional Divisions of the Endoplasmic Reticulum

#### 1. Rough Endoplasmic Reticulum (RER)
Also known as the **granular endoplasmic reticulum**, the RER is distinguished by the presence of [[ribosomes]] attached to its outer (cytoplasmic) membrane surface.
* **Protein Biosynthesis:** It is the primary site for the translation of [[Transcription|messenger RNA]] into membrane proteins, secretory proteins, and proteins destined for other organelles (like [[lysosomes]]).
* **Protein Folding:** Facilitates the initial folding of polypeptide chains and the formation of disulfide bonds. This process is heavily assisted by helper proteins known as chaperones.
* **Quality Control:** Utilizes a mechanism called ER-associated degradation (ERAD) to identify, target, and destroy misfolded proteins before they can cause cellular damage.

#### 2. Smooth Endoplasmic Reticulum (SER)
Also known as the **agranular endoplasmic reticulum**, the SER lacks ribosomes on its surface and serves several distinct metabolic, synthetic, and storage functions.
* **Lipid and Cholesterol Synthesis:** Synthesizes cellular lipids and is a primary site for [[cholesterol synthesis]], particularly within the liver.
* **Steroid Biosynthesis:** Crucial for the production of [[steroid hormones]]. It is abundant in the [[adrenal cortex]] (synthesizing [[aldosterone]] and [[cortisol]]) and the gonads (synthesizing [[testosterone]] in the testis and [[estrogens]] in the ovary).
* **Detoxification (Xenobiosis):** Catabolizes drugs, toxins, and carcinogens. This function is predominantly carried out in [[Bilirubin Metabolism|hepatocytes]] by the [[cytochrome P450]] (CYP450) enzyme system.
* **Calcium Storage:** Responsible for sequestering and regulating calcium ions utilized in various cellular signaling pathways.

#### 3. Sarcoplasmic Reticulum (Specialized SER)
This is a highly modified form of smooth ER found in skeletal muscle, [[cardiac muscle]], and smooth muscle cells.
* **Function:** Specifically adapted for the storage and rapid release of intracellular calcium ions (Ca2+). The release of calcium ions into the cytosol acts as the direct trigger for [[Mechanism of Skeletal Muscle Contraction|muscle contraction]] (a process known as [[excitation-contraction coupling]]).

### Comparison of RER and SER

| Feature | Rough Endoplasmic Reticulum (RER) | Smooth Endoplasmic Reticulum (SER) |
| :--- | :--- | :--- |
| **Surface Appearance** | Granular (studded with ribosomes) | Agranular (lacks ribosomes) |
| **Primary Function** | Protein synthesis, folding, and quality control | Lipid synthesis, drug detoxification, calcium storage |
| **Key Associated Molecules** | Chaperones, messenger RNA | Cytochrome P450 enzymes |
| **Abundant Locations** | Glandular and secretory cells (e.g., pancreatic acinar cells) | Liver, adrenal cortex, gonads, muscle cells |

### ER to Golgi Transport
Substances synthesized in the ER (especially proteins) must be packaged and processed before reaching their final cellular or extracellular destinations.
* Synthesized products are moved through the tubular network toward portions of the SER that lie adjacent to the [[Golgi apparatus]].
* Small envelopes of the SER constantly pinch off to form transport vesicles.
* These vesicles, containing synthesized proteins and lipids, diffuse through the cytosol and fuse with the *cis* face of the Golgi apparatus for further post-translational modification, sorting, and packaging.

### Mnemonic
**Functions of the Smooth ER: The 4 S's**
* **S**ynthesizes **S**teroids
* **S**ynthesizes lipids
* **S**equesters calcium (as the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]])
* **S**hreds toxins (detoxification via cytochrome P450)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
