---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 367
---

# Regulation of Complement Pathways

The [[Complement system]] is antigen non-specific and is capable of attacking invading microorganisms as well as host cells. To prevent self-damage and autoimmune pathology, several regulatory mechanisms have evolved. A series of `regulatory proteins inactivate various `complement components at different stages to restrict complement activity exclusively to designated target cells.

### Stages of Complement Regulation

#### 1. Regulation at the Initiation Stage

- **C1 esterase inhibitor (C1 INH):**
  - Binds to activated `C1r and `C1s.
  - _Action:_ Blocks the initiation of the Classical pathway.

#### 2. Regulation at the Convertase Stage (C3/C5 Convertases)

- **Factor I:**
  - A protease enzyme in the serum.
  - _Action:_ Cleaves and permanently inactivates `C3b and `C4b.
- **Factor H:**
  - _Action:_ Binds to `C3b` and acts as a crucial cofactor for `Factor I`. It specifically regulates the `Alternative pathway by halting the `C3 convertase formation.
- **C4 binding protein (C4bp):**
  - _Action:_ Binds to `C4b` and acts as a cofactor for `Factor I` to regulate the `Classical pathway` and Lectin pathway.
- **Decay accelerating factor (DAF or CD55):**
  - A membrane-bound regulatory protein found on host cells.
  - _Action:_ Accelerates the decay (dissociation) of `C3 convertase` (`C14b2a and `C3bBb), preventing complement activation on self-cells.

#### 3. Regulation at the Membrane Attack Complex (MAC) Stage

- **CD59 (Protectin):**
  - A cell-surface protein.
  - _Action:_ Inhibits Membrane attack complex (`MAC) formation by physically blocking the binding of `C9 to the C5b678 complex.
- **S protein (Vitronectin):**
  - A soluble serum protein.
  - _Action:_ Binds to the fluid-phase C5b67 complex and inhibits MAC formation by blocking `C9` binding, preventing it from inserting into innocent bystander host cells.

#### 4. Regulation of Inflammatory Mediators

- **Anaphylatoxin inactivator (Serum carboxypeptidase N):**
  - _Action:_ Enzymatically inactivates `anaphylatoxins (`C3a, `C4a, and `C5a) to control the inflammatory response, preventing excessive vasodilation and chemotaxis.

> [!warning] Diagram Alert
> flowchart showing the sites of action of various complement regulatory proteins on the classical, alternative, and lectin pathways

### Clinical Correlates: Complement Deficiency Diseases

Deficiencies in `complement regulatory proteins lead to uncontrolled complement activation, which manifests as severe autoimmune or inflammatory diseases.

| Regulatory Protein Deficiency | Pathway/Mechanism Affected                                             | Associated Disease/Pathology                                  |
| :---------------------------- | :--------------------------------------------------------------------- | :------------------------------------------------------------ |
| **C1 esterase inhibitor**     | Overactive `Classical pathway`                                         | **Hereditary angioneurotic edema**                        |
| **Factor I**                  | Deregulated `Classical pathway` (overconsumption of `C3)               | Immune complex disease, recurrent pyogenic infections |
| **Factor H**                  | Deregulated `Alternative pathway` (increased `C3 convertase` activity) | `Immune complex disease`, recurrent `pyogenic infections`     |
| **DAF (CD55)** & **CD59**     | Deregulated `C3 convertase` & increased `RBC lysis                     | **[[Paroxysmal nocturnal hemoglobinuria]]** (`PNH)            |

> **💡 Mnemonic to remember Key Deficiencies:**
>
> - **C1** inhibitor deficiency -> **C**an't control swelling -> **Hereditary angioneurotic edema**
> - **DAF** (55) and **CD59** deficiency -> **D**ecay **A**t **F**ive-five -> At **N**ight they lyse -> **Paroxysmal nocturnal hemoglobinuria** (PNH)
> - **Factor H** -> **H**alts the **Alternative** pathway.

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
