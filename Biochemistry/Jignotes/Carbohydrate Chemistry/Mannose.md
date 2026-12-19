---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 159
---
# Mannose

### Mannose (An Aldohexose)

**Mannose** is a biologically important monosaccharide belonging to the class of hexoses (containing six carbons) and aldoses (containing an aldehyde group). 

#### Structural Characteristics and Isomerism
*   **Epimerism:** Mannose is the C-2 epimer of [[glucose]]. This means they differ structurally only in the orientation of the hydrogen and hydroxyl groups around the second carbon atom.
*   **Natural Occurrence:** The D-isomer (**D-Mannose**) is the naturally occurring and physiologically relevant form in the human body.

> [!warning] Diagram Alert
> Chemical structure comparison of D-glucose and D-mannose highlighting the C-2 epimer difference

#### Sources and Distribution
*   It does not occur free in nature but is widely distributed in combination as the polysaccharide **mannan** (e.g., found in the ivory nut).
*   In the human body, it is predominantly found as a structural constituent of **[[glycoproteins]]**, **[[mucoproteins]]**, **[[glycolipids]]**, and **blood group substances**.

#### Chemical Properties and Reactions

| Reaction Type | Reagents / Process | Product / Outcome | Clinical/Biochemical Significance |
| :--- | :--- | :--- | :--- |
| **Reduction** | Reduction of the aldehyde group | **[[Mannitol]]** (a sugar alcohol) | Used medically as an **[[osmotic diuretic]]** to rapidly reduce [[cerebral edema]] and intracranial tension. |
| **Oxidation** | Strong oxidation of both C-1 and C-6 | **Mannaric acid** (a saccharic acid) | Represents the fully oxidized dicarboxylic acid derivative of mannose. |
| **[[Osazone]] Formation** | Reaction with phenylhydrazine | Needle-shaped / broomstick / sheaves of corn crystals | Forms the exact same osazone as glucose and [[fructose]] because the structural differences at C-1 and C-2 are masked via an enediol intermediate during the reaction. |

#### Biochemical and Physiologic Roles
*   **Glycoprotein Structure:** Mannose is a critical component of the common pentasaccharide core of **N-linked glycoproteins**. This core typically consists of three mannose residues and two N-acetylglucosamine (GlcNAc) residues linked to an [[asparagine]] residue on the protein.
*   **Lysosomal Targeting:** Newly synthesized [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] are tagged with a **Mannose 6-phosphate** marker in the Golgi apparatus. This specific "sugar code" acts as a targeting signal that directs these enzymes to the [[lysosomes]] rather than being secreted into the extracellular space.
*   **Immune System Function:** **Mannose-binding lectin** (**MBL**) is a plasma protein that binds to mannose residues on the surface of invading bacteria, playing a key role in the innate immune response and activating the complement system.
*   **Precursor for Amino Sugars:** It is utilized in the synthesis of mannosamine, which then condenses with pyruvic acid to form **Neuraminic acid** (the precursor to Sialic acid or [[N-acetylneuraminic acid]]).

#### Metabolism of Mannose
1.  **Phosphorylation:** Mannose is phosphorylated by the enzyme hexokinase to form **Mannose 6-phosphate**.
2.  **Isomerization:** Mannose 6-phosphate is reversibly isomerized to Fructose 6-phosphate by the enzyme **phosphomannose isomerase**.
3.  **Entry into Glycolysis:** The resulting Fructose 6-phosphate can seamlessly enter the [[glycolysis]] pathway for energy production.

#### Associated Clinical Disorders
*   **I-cell disease (Inclusion cell disease):**
    *   **Defect:** Deficiency of the enzyme **GlcNAc phosphotransferase** in the cis-Golgi apparatus.
    *   **Mechanism:** The cell fails to attach the Mannose 6-phosphate tag to newly synthesized lysosomal hydrolases.
    *   **Consequence:** Enzymes are inappropriately secreted into the plasma instead of reaching the lysosomes, leading to intracellular accumulation of undegraded [[glycosaminoglycans]] and [[sphingolipids]] (forming inclusion bodies).
*   **Alpha-Mannosidosis and Beta-Mannosidosis:**
    *   These are lysosomal storage disorders caused by genetic deficiencies in α-mannosidase or β-mannosidase, respectively. They lead to impaired degradation of glycoproteins and the toxic accumulation of mannose-rich oligosaccharides in tissues.
*   **Congenital Disorders of Glycosylation (CDG Type 1b):**
    *   Caused by a defect in the enzyme **phosphomannose isomerase**.
    *   Presents with hypoglycemia, vomiting, protein-losing enteropathy, and hepatic fibrosis.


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
