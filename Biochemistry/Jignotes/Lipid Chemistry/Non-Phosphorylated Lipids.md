---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 225
---

# Non-Phosphorylated Lipids

### Definition and Core Structure
Non-phosphorylated lipids are a diverse group of complex lipids that, by definition, lack a phosphoric acid group. In biological systems, the most prominent members of this class are the **[[Glycolipids]]** (specifically, **[[Glycosphingolipids]]**). 

Instead of a [[glycerol]] backbone, these lipids are built on a 3-carbon amino alcohol called **[[Sphingosine]]**. 
* When a [[Lipids|Fatty acid]] attaches to the amino group of Sphingosine via an amide linkage, it forms a **[[Ceramide]]**. 
* Ceramide acts as the central structural backbone for all Glycosphingolipids. 
* The attachment of different carbohydrate moieties (sugars) to the primary hydroxyl group of Ceramide dictates the specific type of non-phosphorylated lipid formed.

> [!warning] Diagram Alert
> structural components of glycosphingolipids showing sphingosine backbone attached to a fatty acid to form ceramide and a carbohydrate head group

---

### Classification of Non-Phosphorylated Lipids
Based on the complexity and type of the attached carbohydrate chain, Glycosphingolipids are divided into four major groups:

#### 1. Cerebrosides (Ceramide Monohexosides)
These are the simplest Glycolipids. They contain a single sugar residue (either [[glucose]] or [[galactose]]) attached to Ceramide.
* **Glucocerebroside** (*Ceramide + Glucose*): Primarily found in extraneural tissues.
* **Galactocerebroside** (*Ceramide + Galactose*): Highly abundant in brain tissue and nervous tissue, forming an important structural component of the myelin sheath.

#### 2. Globosides (Ceramide Oligosaccharides)
These lipids contain two or more hexoses or hexosamines attached to the Ceramide backbone. 
* They do *not* contain sialic acid.
* Example: **Lactosyl ceramide** (*Ceramide + Galactose + Glucose*), which is an important component of the [[ABO Blood Group System|erythrocyte membrane]].

#### 3. Gangliosides
These are complex Glycolipids that contain an oligosaccharide chain and one or more molecules of **N-acetyl neuraminic acid** (also known as NANA or Sialic acid).
* Due to the presence of NANA, [[Gangliosides]] are negatively charged at physiologic pH.
* They are abundant in the ganglions of the [[central nervous system]] and play critical roles in cell surface recognition and signal transduction.
* **GM1 Ganglioside**: Known biologically as the specific intestinal receptor for the Cholera toxin.
* **GM2 Ganglioside**: Accumulates pathologically in specific lipid storage diseases.
* **GM3 Ganglioside**: The simplest ganglioside (*Ceramide + Glucose + Galactose + NANA*).

#### 4. Sulfolipids (Sulfatides)
These are sulfated glycosphingolipids that carry a negative charge at physiologic pH. 
* The most common example is **Galactocerebroside 3-sulfate**.
* The sulfate group is donated by the active sulfate carrier **Phosphoadenosine phosphosulfate** (PAPS).
* They are found predominantly in the brain and kidneys.

*Mnemonic to remember the hierarchy of carbohydrate addition:* 
**C**ats **G**et **G**ood **S**nacks
**C**erebrosides (1 sugar) -> **G**lobosides (>1 sugar) -> **G**angliosides (+ NANA) -> **S**ulfatides (+ Sulfate)

---

### Biological Functions
* **Structural Integrity**: Essential components of the outer leaflet of the [[plasma membrane]], playing a major role in regulating membrane permeability and fluidity.
* **Nervous System Function**: Form the lipid-rich myelin sheath ensuring rapid nerve impulse conduction.
* **Cellular Recognition & Immunity**: Act as specific cell surface receptors (e.g., GM1 for toxins) and define antigenic determinants (e.g., the ABO blood group antigens are primarily Glycosphingolipids).
* **Cellular Adhesion**: Involved in [[Phagocytosis|phagocytosis]], contact inhibition, and the prevention of inappropriate cellular proliferation.

---

### Clinical Significance: The Sphingolipidoses
Defects in the lysosomal degradation of Non-phosphorylated lipids lead to a group of [[lysosomal storage diseases]] called **Sphingolipidoses**. Because the synthetic pathways are normal, these lipids progressively accumulate in various tissues, predominantly the brain, liver, and [[spleen]].

| Disease | Deficient Enzyme | Accumulated Lipid | Major Clinical Features |
| :--- | :--- | :--- | :--- |
| **[[Gaucher's disease]]** | beta-Glucosidase (Glucocerebrosidase) | Glucocerebroside | Most common lysosomal storage disease. Hepatosplenomegaly, [[osteoporosis]] (Ehrlenmeyer flask deformity), crumpled tissue paper macrophages (Gaucher cells). |
| **Krabbe's disease** | beta-Galactosidase (Galactocerebrosidase) | Galactocerebroside | Severe mental retardation, near-total loss of [[Signal Transmission in Myelinated Fibers\|myelin]], globoid bodies in brain white matter. |
| **[[Metachromatic leukodystrophy]]** | Arylsulfatase A | Sulfogalactocerebroside (Sulfatide) | Demyelination, progressive paralysis, nerves stain yellow-brown with cresyl violet (metachromasia). |
| **[[Lysosomal Storage Diseases\|Fabry's disease]]** | alpha-Galactosidase | Globotriaosylceramide (Ceramide trihexoside) | X-linked recessive. Red-purple skin rash (Angiokeratoma), painful neuropathy, progressive [[Acute renal failure\|renal failure]]. |
| **[[Tay-Sachs disease]]** | Hexosaminidase A | Ganglioside GM2 | Severe mental retardation, blindness, cherry-red spot on macula, *no hepatosplenomegaly*. |
| **Sandhoff disease** | Hexosaminidase A and B | Ganglioside GM2 and Globoside | Similar to Tay-Sachs disease but with visceral involvement. |
| **GM1 gangliosidosis** | beta-Galactosidase | Ganglioside GM1 | Hepatosplenomegaly, skeletal deformities, cherry-red spot. |

> [!warning] Diagram Alert
> Flowchart of sphingolipid degradation pathways highlighting the specific lysosomal enzymes responsible for converting gangliosides, globosides, sulfatides, and cerebrosides down to ceramide, indicating where enzyme blocks cause specific sphingolipidoses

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
