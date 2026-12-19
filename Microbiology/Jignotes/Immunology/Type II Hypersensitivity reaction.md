---
status: pending
tags: []
  [
    Type_II_Hypersensitivity,
    Cytotoxic_Hypersensitivity,
    IgG,
    IgM,
    Autoimmune_hemolytic_anemia,
    Goodpastures_syndrome,
    Rheumatic_fever,
    Myasthenia_gravis,
    Opsonization,
    Complement_system,
  ]
subject: Microbiology
topic: Immunology
up: 387
---

### Type II Hypersensitivity Reaction

#### Definition and Core Concepts

A `Type II hypersensitivity reaction (also known as `cytotoxic hypersensitivity) is an immune-mediated host injury triggered by [[antibodies]] interacting with specific `antigens.

- **Primary Mediators:** The reaction is predominantly mediated by [[IgG]] or, more rarely, [[IgM]] antibodies.
- **Target Antigens:** The antibodies target three main categories of antigens:
  1.  **Host cell surface antigens:** Such as RBC membrane antigens (e.g., [[blood group antigens]] and Rh antigens).
  2.  **Extracellular matrix antigens:** Such as type IV collagen in the `basement membrane.
  3.  **Exogenous antigens:** Foreign substances, such as a `drug, that become absorbed onto the surface of the host's cells.

> [!warning] Diagram Alert
> flowchart showing the binding of IgG/IgM to a host cell surface antigen, leading to three branching pathways: complement activation (MAC lysis), opsonization/phagocytosis, and cellular dysfunction (receptor blockade or stimulation)

#### Pathophysiological Mechanisms

Once the `autoantibodies bind to the target cells or tissues, tissue damage or dysfunction occurs through several distinct effector mechanisms:

1.  **Complement-Mediated Lysis:** The antigen-antibody complex activates the classical `complement pathway, culminating in the formation of the membrane attack complex (MAC). This complex creates pores in the target cell membrane, resulting in direct cell damage, swelling, and lysis.
2.  **Opsonization and Phagocytosis:** The `antibodies` and `complement components (like C3b) coat the target cells (opsonization). This marks the cells (such as `red blood cells or [[platelets]]) for rapid clearance and [[Phagocytosis|phagocytosis]] by [[macrophages]] localized in the `reticuloendothelial system (liver and spleen).
3.  **Cellular Dysfunction (Stimulation or Inhibition):** In some instances, the binding of the [[antibody]] does not lead to cell death but alters the function of the cell.
    - _Stimulation:_ Antibodies can mimic natural ligands, causing overstimulation of the target cell. This is sometimes classified separately as a **Type V (Stimulatory Type) hypersensitivity reaction**, which is a modification of Type II. For example, the long-acting thyroid stimulator (`LATS) is an antibody against thyroid cells that stimulates excessive secretion of [[Thyroid Hormones|thyroid hormone]].
    - _Inhibition:_ Antibodies can block cellular receptors, preventing them from interacting with their natural ligands (e.g., [[Myasthenia gravis]]).

#### Clinical Examples and Associated Diseases

| Disease / Clinical Syndrome                                       | Target Antigen                                                     | Pathogenic Mechanism                                                                                                                     |
| :---------------------------------------------------------------- | :----------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------- |
| **[[Auto-immune hemolytic anemia\|Autoimmune hemolytic anemia]]** | `RBC membrane proteins                                             | Autoantibodies trigger complement-mediated lysis or antibody-mediated opsonization of [[Red Cells\|RBCs]].                               |
| **Drug-induced hemolytic anemia**                                 | Drugs altering red cell membrane antigens                      | Exogenous drugs coat the cell, triggering immune destruction.                                                                            |
| **Idiopathic thrombocytopenic purpura**                           | Platelet membrane proteins (`glycoproteins IIb-IIIa or `Ib-IX) | Opsonization leading to the destruction of `platelets` by `macrophages`.                                                                 |
| **[[Pernicious anemia]]**                                         | [[Vitamin B12\|Intrinsic factor]]                                  | Autoantibodies target intrinsic factor, a membrane-bound protein on `gastric parietal cells, blocking Vitamin B12 absorption.            |
| **Goodpasture's syndrome**                                    | Basement-membrane antigens (`Type IV collagen)                 | Autoantibodies bind to glomeruli and lung alveoli, followed by complement-mediated progressive `kidney damage and `pulmonary hemorrhage. |
| **[[Rheumatic fever]]**                                           | `Myocardium ([[tropomyosin]] and [[myosin]])                       | Cross-reacting antibodies initially generated against streptococcal antigens mistakenly attack the heart.                            |
| **Myasthenia gravis**                                             | [[Acetylcholine receptors]] at the `neuromuscular junction         | Antibodies block receptor function (Type II reaction).                                                                                   |
| **[[Hemolytic disease of the newborn]]**                          | `Rh antigens` on fetal `RBCs`                                      | Maternal IgG crosses the placenta and destroys fetal RBCs (`Rh incompatibility).                                                         |
| **Blood transfusion reactions**                                   | [[ABO Blood Group System\|ABO blood group antigens]]               | Preformed antibodies react with mismatched donor RBCs, causing intravascular hemolysis.                                                  |

_(Note: Myocarditis in [[Chagas disease]] is also cited as involving Type II hypersensitivity mechanisms.)_

---

**Easy-to-Remember Mnemonic for Hypersensitivity Reactions**

Remember the word **ACID** to easily recall the mechanisms of the four classical types of hypersensitivity:

- **A** – **A**llergic / **A**naphylactic (Type I)
- **C** – **C**ytotoxic (Type II)
- **I** – **I**mmune complex deposition (Type III)
- **D** – **D**elayed / Cell-mediated (Type IV)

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
