---
status: pending
tags: []
  [
    Complement_system,
    Classical_pathway,
    Alternative_pathway,
    Lectin_pathway,
    Membrane_attack_complex,
    Innate_immunity,
    Acquired_immunity,
    Opsonization,
    Anaphylatoxins,
  ]
subject: Microbiology
topic: Immunology
up: 363
---

# Complement Pathways

### General Properties of the Complement System

The [[complement system]] is a network of approximately 20 non-specific proteins present in normal human and animal serum. It constitutes roughly 10-15% of total human serum globulins and is primarily activated by antigen-antibody complexes or microbial surfaces.

- **Heat-lability:** The complement as a whole is heat-labile and can be inactivated by heating at 56°C for 30 minutes.
- **Species Non-specific:** `Complements are present in all mammals, birds, amphibians, and fish, and components from one species can react with antibodies from another.
- **Immunological Bridge:** Depending on the activation pathway, the `complement system` serves as a critical bridge between [[innate immunity]] and [[acquired immunity]].

### The Three Complement Pathways

> [!warning] Diagram Alert
> flowchart showing the classical, alternative, and lectin complement activation pathways converging at c3 and leading to the terminal membrane attack complex

#### 1. Classical Pathway

The classical pathway is a primary mediator of `acquired immunity`.

- **Initiation:** It is triggered by an antigen-antibody complex. Free antibodies cannot fix complement; they must be bound to an [[antigen]]. Only [[IgM]] and specific subclasses of [[IgG]] (IgG1, IgG2, IgG3) can initiate this pathway. Because `IgM` is a pentamer, a single `IgM` molecule is highly efficient at initiating the cascade, whereas `IgG` requires two molecules.
- **Activation Sequence:** `C1q binds to the Fc portion of the antibody in the presence of calcium ions, which sequentially activates `C1r and `C1s.
- **Convertase Formation:** Activated `C1s` acts as an esterase, cleaving `C4 into `C4a (an anaphylatoxin) and `C4b. `C4b`attaches to the target surface and, alongside magnesium ions, cleaves`C2 into `C2a and [[C2b]]. The larger fragment `C2a`merges with`C4b`to form`C14b2a (or simply C4b2a), which is designated as the `C3 convertase.
- The `C3 convertase` splits `C3 into `C3a and `C3b. The `C3b`fragment joins the enzyme complex to form`C14b2a3b, which functions as the `C5 convertase.

#### 2. Alternative Pathway

The `alternative pathway functions within `innate immunity` and bypasses the need for specific antibodies.

- **Initiation:** It is directly activated by [[Septic Shock|endotoxin]] (LPS) from `gram-negative bacteria, [[teichoic acid]] from `gram-positive bacteria, or `zymosan from yeast cell walls.
- **Activation Sequence:** Pre-existing, circulating `C3b` binds to the microbial surface. `Factor B attaches to this bound `C3b`and is cleaved by`Factor D into Ba and Bb fragments.
- **Convertase Formation:** This union creates `C3bBb, the alternative `C3 convertase`. `Properdin stabilizes this complex.
- The addition of another `C3b` molecule creates C3bBb3b, functioning as the alternative `C5 convertase`.

#### 3. Lectin Pathway

The lectin pathway also operates as a component of `innate immunity`.

- **Initiation:** Activated when host mannose binding lectins (`MBL) bind to [[mannose]] carbohydrate residues on the surface of microbial pathogens.
- **Activation Sequence:** `MBL` forms a complex with MBL-associated serine protease (`MASP), which functions identically to C1r and C1s.
- **Convertase Formation:** The MBL/MASP complex cleaves `C4`and`C2`, directly generating the `C3 convertase` (`MBL/MASP-C4b2a). Addition of `C3b`forms the`C5 convertase` (`MBL/MASP-C4b2a3b).

### Comparison of the Three Complement Pathways

| Feature                       | Classical Pathway          | Alternative Pathway           | Lectin Pathway                  |
| :---------------------------- | :------------------------- | :---------------------------- | :------------------------------ |
| **Primary Initiator**         | `Antigen-antibody complex` | `Endotoxin` / `Teichoic acid` | `Mannose` carbohydrate residues |
| **First Component Activated** | `C1                        | `C3b`                         | `C4` (via `MBL`)                |
| **C3 Convertase**             | `C14b2a`                   | `C3bBb`                       | `MBL/MASP-C4b2a`                |
| **C5 Convertase**             | `C14b2a3b`                 | `C3bBb3b`                     | `MBL/MASP-C4b2a3b`              |
| **Type of Immunity**          | `Acquired immunity`        | `Innate immunity`             | `Innate immunity`               |

### The Terminal Pathway: Membrane Attack Complex (MAC)

All three pathways converge at the activation of `C5.

- The `C5 convertase` cleaves `C5` into `C5a and `C5b.
- `C5b` attaches to the target cell membrane and sequentially recruits `C6, `C7, `C8, and `C9.
- The final assembly of C5b6789 constitutes the Membrane attack complex (`MAC).
- The `MAC` forms pores or channels in the target cell membrane, allowing free passage of ions and water, culminating in osmotic swelling, lysis, and cell death.

### Effector Functions of Complement

\*Mnemonic to remember the major effector functions: **OIL\***

- **O**psonization: `C3b` and `C4b` coat the surfaces of microbes, which are then recognized by [[complement receptors]] (`CR1) on `phagocytes, massively enhancing [[Phagocytosis|phagocytosis]].
- **I**nflammation (Chemotaxis & Anaphylaxis): Complement by-products `C3a`, `C4a`, and `C5a` act as `anaphylatoxins. They bind to `mast cells and [[basophils]], inducing degranulation and the release of [[histamine]], which increases vascular permeability and smooth muscle contraction. `C5a` and the unbound C567 complex also serve as powerful chemotactic agents, recruiting [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]] to the site of infection.
- **L**ysis: Direct cell destruction of bacteria, enveloped viruses, and tumor cells via the `Membrane attack complex` (`MAC`).
- _(Additional Function)_ **Immune Complex Clearance:** Soluble immune complexes coated with `C3b`bind to`CR1`receptors on[[Red Cells\|erythrocytes]] ([[Red Cells|RBCs]]). The `RBCs`transport these complexes to the`liver and [[spleen]], where they are safely stripped and phagocytosed by local `macrophages`.

### Complement Deficiency Disorders

Deficiencies in complement components or their regulatory proteins lead to distinct pathological states.

| Deficient Component             | Associated Clinical Condition                                                                                                         |
| :------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------ |
| **C1, C2, C4**                  | [[Systemic lupus erythematosus]] (`SLE), [[glomerulonephritis]], recurrent pyogenic infections.                                   |
| **C3** (Most common deficiency) | Recurrent `pyogenic infections`.                                                                                                      |
| **C5, C6, C7, C8, C9** (`MAC`)  | Disseminated `Neisseria infections (e.g., meningococcal disease or gonococcal disease).                                       |
| **C1 esterase inhibitor**       | Hereditary angioneurotic edema (due to overactive classical pathway and kinin release).                                           |
| **DAF and CD59**                | [[Paroxysmal nocturnal hemoglobinuria]] (`PNH) (due to unregulated lysis of RBCs).                                                    |
| **Factor H or Factor I**        | Immune complex disease, recurrent `pyogenic infections` (due to unregulated alternative/classical pathway overconsumption of C3). |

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
