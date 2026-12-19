---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 188
---

# Blood group antigens

### Biochemistry of ABO Blood Group Antigens

The blood group antigens of the [[ABO Blood Group System|ABO system]] and Lewis system are carbohydrate structures found on the surfaces of red blood cells and in various bodily secretions. They act as specific identity tags that play a critical role in [[Cross Matching and Principles of Blood Transfusion\|blood transfusion]], cell-cell recognition, and immune response. 

#### Chemical Nature of Blood Group Antigens
Depending on their location in the body, these carbohydrate antigens are covalently linked to different base molecules:
*   **On the erythrocyte membrane:** They exist primarily as [[glycosphingolipids]] (specifically [[globosides]], where an oligosaccharide chain is attached to a [[ceramide]] lipid base).
*   **In bodily secretions (saliva, gastric juice, mucus):** They exist as [[glycoproteins]] and mucins (carbohydrate chains attached to a polypeptide backbone, generally via *O-glycosidic linkages* to [[serine]] or [[threonine]] residues).

#### Biosynthesis of ABO Antigens
The synthesis of blood group antigens is determined by the stepwise, enzyme-catalyzed addition of specific monosaccharides. The enzymes responsible for these additions are glycosyltransferases, which are encoded by specific genetic loci (the H, A, and B genes).

> [!warning] Diagram Alert
> flowchart showing the stepwise addition of sugar residues to the precursor oligosaccharide to form H, A, and B antigens on red blood cell membranes

**1. Formation of the H Antigen (The Universal Precursor)**
*   The basic precursor oligosaccharide chain ends with a [[galactose]] residue.
*   The **H gene** codes for the enzyme **fucosyl transferase**.
*   This enzyme attaches a molecule of **L-fucose** to the terminal galactose via an $\alpha$-1,2 linkage.
*   This newly formed structure is called the **H antigen** (or H substance). The H antigen serves as the essential foundational building block for both A and B antigens.

**2. Formation of A and B Antigens**
Individuals possess varying alleles (A, B, or O) that determine the fate of the H antigen:
*   **Blood Group A:** The A allele codes for **N-acetylgalactosaminyl transferase**. This enzyme adds **N-acetylgalactosamine** via an $\alpha$-1,3 linkage to the galactose residue of the H antigen.
*   **Blood Group B:** The B allele codes for **galactosyl transferase**. This enzyme adds another **galactose** molecule via an $\alpha$-1,3 linkage to the galactose residue of the H antigen.
*   **Blood Group AB:** The individual has both alleles and thus expresses both glycosyltransferases, successfully forming both A and B antigens on their cells.
*   **Blood Group O:** The O allele produces a non-functional, inactive protein. No further sugars are added to the H antigen. Therefore, O blood type cells express only the unmodified H antigen on their surface.

#### Immunodominant Sugars
The specific terminal sugar molecule that dictates the immunological specificity of the blood group is known as the immunodominant sugar. 

| Blood Group | Gene Present | Enzyme Expressed | Immunodominant Sugar |
| :--- | :--- | :--- | :--- |
| **Type A** | A gene | N-acetylgalactosaminyl transferase | N-acetylgalactosamine (GalNAc) |
| **Type B** | B gene | galactosyl transferase | Galactose (Gal) |
| **Type AB** | A and B genes | Both enzymes | Both GalNAc and Gal |
| **Type O** | None (O allele is inactive) | None (precursor remains unmodified) | L-fucose (from the underlying H substance) |

> **Mnemonic for Immunodominant Sugars:** 
> * **A** is for **A**cetylgalactosamine (**A-NAG**).
> * **B** is for **B**asic Galactose (**B-GAL**).

#### The Bombay Phenotype (Oh)
The **Bombay phenotype** is a rare but highly significant genetic variant in [[Transfusion#Transfusion Medicine|transfusion medicine]]. 
*   **Genetic Defect:** These individuals inherit two recessive *h* alleles (genotype **hh**) instead of the normal *H* allele. 
*   **Biochemical Consequence:** Because they lack a functional H gene, they cannot produce fucosyl transferase. Consequently, they cannot attach L-fucose to the precursor chain, meaning they **cannot synthesize the H antigen**.
*   **Clinical Presentation:** Even if these individuals possess normal A or B genes, they cannot form A or B antigens because the foundational H antigen is missing. In routine blood typing, their blood mimics **Blood Group O**. 
*   **Transfusion Implication:** Unlike normal Group O individuals, patients with the Bombay phenotype produce **anti-H antibodies** in addition to anti-A and anti-B antibodies. If given normal Group O blood (which contains H antigens), they will experience a severe, fatal hemolytic transfusion reaction. They can only receive blood from another person with the Bombay phenotype.

#### Secretor Status (The Se Gene)
Blood group antigens can also be found in body fluids (like saliva, semen, and tears). The ability to secrete these antigens is genetically determined by the **Se gene** (secretor gene).
*   The Se gene codes for a specific fucosyl transferase that operates exclusively in [[Cholinergic Drugs|exocrine glands]] (not in erythrocytes).
*   Individuals with **SeSe** or **Sese** genotypes secrete A, B, and H antigens into their bodily fluids.
*   Individuals with the **sese** genotype (non-secretors) do not secrete these antigens, although their [[Red Cells|erythrocytes]] still fully express ABO antigens.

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
