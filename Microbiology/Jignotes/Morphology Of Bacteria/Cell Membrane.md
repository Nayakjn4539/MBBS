---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 34
---

# Cell Membrane

### Bacterial Cell Membrane

The [[Cell Membrane#Bacterial Cell Membrane|bacterial cell membrane]] (also known as the `cytoplasmic membrane or [[plasma membrane]]) is a vital, selectively permeable boundary enclosing the [[cytoplasm]]. Because bacteria lack membrane-bound intracellular organelles like [[mitochondria]], this structure takes on numerous critical physiological roles.

#### Structural Features

- **Composition:** It is a typical "unit membrane" composed of a `phospholipid bilayer and upwards of 200 different `integral proteins and `peripheral proteins.
- **High Protein Density:** Proteins account for approximately 70% of the membrane's mass, a significantly higher proportion than found in `mammalian cell membranes.
- **Dynamic Fluidity:** The membrane operates as a highly dynamic fluid mosaic model. Bacteria can modulate the ratio of [[saturated fatty acids]] and [[unsaturated fatty acids]] to maintain optimal fluidity (at least 50% must be semifluid for cellular growth, especially at low temperatures).
- **Mesosomes:** These are vesicular, convoluted invaginations of the `plasma membrane` (more prominent in `Gram-positive bacteria). They are thought to be the principal sites of `respiratory enzymes and assist in coordinating nuclear division and `cell wall synthesis, though some consider them preparation artifacts.

> [!warning] Diagram Alert
> schematic representation of the bacterial fluid mosaic phospholipid bilayer showing integral membrane proteins, hopanoids, and the absence of sterols

#### Variations and Special Cases

The bacterial membrane features unique variations compared to eukaryotic cells:

- **Absence of Sterols:** Unlike eukaryotic membranes, most bacterial cell membranes completely lack `sterols (such as [[cholesterol]]).
- **Hopanoids:** To compensate for the lack of sterols, many bacteria contain structurally related, sterol-like compounds called `hopanoids that fulfill the same membrane-stabilizing function.
- **The Mycoplasma Exception:** Species within the genera [[Mycoplasma Pneumoniae|Mycoplasma]] and `Ureaplasma entirely lack a `cell wall. To survive without this rigid outer shell, they uniquely incorporate `sterols`(scavenged from their host) into their`cell membrane to provide structural rigidity.
- **L-forms:** These are `cell wall deficient bacteria (derived from normal bacteria due to spontaneous mutation or `antibiotic exposure) that rely solely on their cell membrane for boundaries.

| Feature                 | Bacterial Cell Membrane                     | Eukaryotic Cell Membrane           |
| :---------------------- | :------------------------------------------ | :--------------------------------- |
| **Sterols**             | Absent (except `Mycoplasma` & `Ureaplasma`) | Present (`cholesterol`)            |
| **Protein Content**     | High (~70%)                                 | Lower                              |
| **Respiratory Enzymes** | Present                                     | Absent (located in `mitochondria`) |
| **Hopanoids**           | Frequently Present                          | Absent                             |

#### Functions of the Cell Membrane

The bacterial cell membrane is a multi-tasking powerhouse.

_Mnemonic to remember the core functions of the bacterial cell membrane:_ **SPARE**

- **S**ynthesis of cell wall and lipids
- **P**ermeability and transport
- **A**TP generation (Respiration)
- **R**eceptors for chemotaxis
- **E**xcretion of enzymes and toxins

1.  **Selective Permeability & Transport:** Acts as an osmotic barrier. It controls the transport of solutes via specific [[transport proteins]] utilizing [[facilitated diffusion]] and [[active transport]].
2.  **Electron Transport & ATP Generation:** In aerobic species, it houses the [[electron transport chain]] and the enzymes required for [[Oxidative Phosphorylation|oxidative phosphorylation]], functionally replacing the `mitochondria` of eukaryotes.
3.  **Biosynthetic Functions:** The membrane is the site for synthesizing structural macromolecules. It holds the carrier lipids (like `bactoprenol) upon which `peptidoglycan subunits are assembled and shuttled across the membrane. Enzymes for phospholipid synthesis are also localized here.
4.  **Excretion/Secretion:** Utilizes specialized secretion systems (e.g., the sec pathway) to export `hydrolytic enzymes, [[Mechanisms of Bacterial Injury#Exotoxins|exotoxins]], and [[pathogenicity factors]] into the `periplasmic space or extracellular environment.
5.  **Chemotactic Systems:** Contains specific [[chemoreceptors]] that detect environmental attractants and repellents, communicating with the `flagellar motor to direct bacterial movement.

#### Demonstration Techniques

Because the cell membrane is extremely thin (5-10 nm), it cannot be resolved using standard light microscopy.

- **Electron Microscopy (EM):** Direct visualization of the `plasma membrane` as a distinct layer requires `transmission electron microscopy (TEM) of ultra-thin slices of the bacteria.
- **Plasmolysis:** When a bacterial cell is placed in a hypertonic solution, the intracellular water escapes, causing the `cytoplasm`and the`cell membrane`to shrink and pull away from the rigid`cell wall`. This shrinkage (`plasmolysis) indirectly demonstrates the distinct presence of the membrane.

#### Inhibitors of the Cell Membrane and Cell Wall Synthesis

The cell membrane and its associated synthetic machinery are critical targets for `antimicrobial agents.

**1. Direct Membrane Disrupters (Bactericidal):**

- **Polymyxins (e.g., [[Polymyxin B]], [[Colistin]]):** Act like cationic detergents. They displace divalent cations in the outer and inner membranes of `Gram-negative bacteria, disrupting membrane integrity and causing lethal leakage of intracellular contents.
- **Daptomycin:** A lipopeptide that inserts into the cell membrane of `Gram-positive bacteria` in a calcium-dependent manner, causing rapid membrane depolarization and cell death.

**2. Inhibitors of Cell Wall Synthesis (Membrane-Associated Targets):**
Because the cell membrane houses the enzymes and carriers for cell wall production, multiple cell wall inhibitors act right at the membrane surface.

- **Bacitracin:** Inhibits the recycling of bactoprenol phosphate (the membrane-bound lipid carrier). By trapping bactoprenol in its phosphorylated state, it prevents the transport of `N-acetylmuramic acid (NAM) and `N-acetylglucosamine (NAG) building blocks across the membrane.
- **Beta-Lactam Antibiotics (e.g., [[Penicillins]], `Cephalosporins):** Target and irreversibly bind to `penicillin-binding proteins (`PBPs). PBPs are membrane-anchored transpeptidases responsible for the final cross-linking of the `peptidoglycan` layer.

#### Clinical Significance

- **Antimicrobial Target:** Due to its compositional differences from eukaryotic membranes (e.g., lack of sterols), it is an excellent target for selectively toxic medications.
- **Endotoxin Shock Mediator:** In `Gram-negative bacteria`, the outer membrane contains `Lipopolysaccharide (LPS). When the cell membrane lyses during an infection or antibiotic treatment, the `Lipid A component of LPS is released, triggering a massive immune response that can lead to fatal [[septic shock]].
- **Biofilm Anchoring:** Membrane structures and secreted polymers are instrumental in forming a `biofilm, rendering infections notoriously resistant to standard antibiotics.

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
