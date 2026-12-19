---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 84
---

# Molecular Characteristics of the Contractile Filaments

### Thick Filaments ([[Myosin]])
The thick filaments of the sarcomere are primarily composed of the protein myosin. Specifically, the form found in skeletal muscle is myosin-II. 

**Structure of a Myosin Molecule:**
Each myosin molecule has a molecular weight of approximately 480,000 and is composed of six polypeptide chains:
*   **Two Heavy Chains:** (Molecular weight: ~200,000 each). These chains wrap spirally around each other to form a double helix, creating the **tail** of the myosin molecule. At one end, the chains fold bilaterally to form two globular polypeptide structures known as the **myosin heads**.
*   **Four Light Chains:** (Molecular weight: ~20,000 each). Two light chains are associated with each myosin head. They help control the function of the head during [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
    *   **Essential light chains (2):** Stabilize the myosin head and are crucial for ATPase activity.
    *   **Regulatory light chains (2):** Regulate ATPase activity and can be phosphorylated by Ca2+/calmodulin-dependent myosin light chain kinase.

**Structure of the Myosin Filament:**
A complete myosin filament is composed of 200 or more individual myosin molecules bundled together.
*   **Body:** Formed by the bundled tails of the myosin molecules.
*   **Cross-bridges:** The protruding arms and globular heads that extend outward from the body of the filament. 
*   **Hinges:** Flexible points on the cross-bridges that facilitate movement during contraction. There are two hinges:
    1.  Where the arm leaves the body of the myosin filament.
    2.  Where the head attaches to the arm.
*   **Active Sites:** Each myosin head contains an **actin binding site** and an **ATP catalytic site** (possessing ATPase activity to hydrolyze [[Adenosine Triphosphate|ATP]] for energy).

> [!warning] Diagram Alert
> diagram illustrating the structure of a single myosin molecule with its heavy and light chains, and the assembly of multiple myosin molecules into a thick filament with protruding cross-bridges

---

### Thin Filaments ([[Actin]])
The thin filaments are approximately 1 micrometer in length and are composed of three major proteins: actin, [[tropomyosin]], and [[troponin]]. These filaments are firmly anchored to the Z disk and interdigitate with the thick filaments.

**1. F-Actin (Filamentous Actin)**
*   The backbone of the thin filament is a double-stranded helix of F-actin.
*   It is a polymer built from multiple **G-actin** (globular actin) molecules, each with a molecular weight of ~42,000.
*   Each G-actin molecule contains one **active site** where a myosin head can bind during muscle contraction.

**2. Tropomyosin**
*   Long, filamentous protein molecules (molecular weight ~70,000; length 40 nm) that wrap spirally around the sides of the F-actin helix.
*   **Function:** In a relaxed state, tropomyosin physically covers the active sites on the actin strands, preventing the myosin heads from binding and initiating contraction.

**3. Troponin Complex**
A complex of three loosely bound globular protein subunits attached periodically along the tropomyosin molecule. It acts as the regulatory switch for contraction.

| Troponin Subunit | Target Affinity | Physiological Function |
| :--- | :--- | :--- |
| **[[Cardiac troponins\|Troponin I]]** | Actin | Anchors the troponin complex to the actin filament and **Inhibits** actin-myosin interaction. |
| **Troponin T** | Tropomyosin | Binds the troponin complex directly to tropomyosin. |
| **Troponin C** | [[Calcium\|Calcium ions]] | Binds free cytosolic calcium ions ($Ca^{2+}$), initiating a conformational change that moves tropomyosin away from the active sites. |

> **Mnemonic for Troponin subunits:**
> * **T**roponin **T** = **T**ies to **T**ropomyosin
> * **T**roponin **I** = **I**nhibits binding (binds actin)
> * **T**roponin **C** = **C**atches **C**alcium

> [!warning] Diagram Alert
> schematic drawing of the thin filament showing the double-helical F-actin strand, the superimposed tropomyosin strands covering the active sites, and the regularly spaced troponin complexes

---

### Additional Structural Proteins of the Sarcomere
To ensure precise alignment and mechanical stability of the contractile filaments, several attachment proteins provide scaffolding:

*   **Titin:** The largest known protein in the body. It is highly elastic and extends from the Z disk to the M line. It acts as a spring, providing structural framework, maintaining the central position of the thick filaments, and providing passive elasticity to the skeletal muscle.
*   **Nebulin:** An elongated cytoskeletal protein that extends along the length of the thin filament and helps regulate its length.
*   **Alpha-actinin:** Anchors the thin filaments directly to the Z line.
*   **Desmin:** Connects the Z lines to the [[sarcolemma]] and binds adjacent myofibrils together.
*   **Dystrophin:** A large rod-like protein that anchors the thin filaments to the [[Pathogenesis of Atherosclerosis|extracellular matrix]] via the dystrophin-glycoprotein complex in the sarcolemma. Mutation or absence of this protein leads to [[Duchenne muscular dystrophy]].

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
