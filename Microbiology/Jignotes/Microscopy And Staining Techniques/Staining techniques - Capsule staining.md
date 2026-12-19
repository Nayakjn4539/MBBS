---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 23
---

# Staining techniques - Capsule staining

### Capsule Staining

Capsule staining is a specialized microscopic technique used to visualize the bacterial capsule or yeast capsule, which is a gelatinous, usually polysaccharide-based protective layer surrounding certain microorganisms. Because capsules do not readily take up standard basic dyes, special techniques such as negative staining or modified positive staining methods are employed.

#### Components of Stain
Depending on the specific technique used, different reagents are required:
*   **For Negative Staining (Most Common)**:
    *   **Acidic dyes**: India ink or Nigrosin.
*   **For the Welch Method**:
    *   **Primary stain**: Hot crystal violet solution.
    *   **Decolorizer / Counterstain**: Copper sulfate solution.
*   **For M'Faydean Capsule Stain (Specific to *Bacillus anthracis*)**:
    *   **Stain**: Polychrome methylene blue stain.

#### Mechanism of Stain Action
*   **Negative Staining**: Acidic dyes like India ink or Nigrosin carry a negative charge and are repelled by the negatively charged bacterial surface. They cannot penetrate the capsule. Instead, they accumulate around the organism, rendering the background dark while leaving the capsule unstained and highly refractile.
*   **Welch Method**: The hot crystal violet solution deeply stains both the bacterial cell and the capsule. Since capsules are highly water-soluble, washing with water would dissolve them. Therefore, a copper sulfate solution is used as a rinse. It removes the excess primary stain from the capsule but not from the cell, and simultaneously gives color to the background.
*   **M'Faydean Reaction**: Utilizes polychrome methylene blue to specifically stain the unique polypeptide capsule (composed of D-glutamate) of *[[Bacillus anthracis]]*. 

#### Procedure

**1. Negative Staining Method (India Ink / Nigrosin)**
1. Place a drop of India ink or Nigrosin near one end of a clean glass slide.
2. Mix a loopful of the bacterial suspension or clinical specimen (e.g., [[cerebrospinal fluid]]) into the dye.
3. Use the edge of a second glass slide to spread the mixture across the slide, creating a thin film.
4. Allow the smear to air dry completely (do not heat-fix, as heat can shrink or destroy the capsule).
5. Examine under the oil immersion objective of a light microscope.

**2. Welch Method**
1. Prepare a smear and allow it to air dry.
2. Flood the smear with hot crystal violet solution.
3. Rinse the slide generously with copper sulfate solution (Do **not** use water).
4. Gently blot dry and observe under the microscope.

> [!warning] Diagram Alert
> A microscopic field showing a dark, opaque background of India ink with several bacterial cells. Each cell is surrounded by a clear, wide, unstained halo representing the capsule

#### Observations
| Staining Technique | Background Appearance | Cell Appearance | Capsule Appearance |
| :--- | :--- | :--- | :--- |
| **Negative Staining (India Ink/Nigrosin)** | Dark / Black | Typically clear or takes up a secondary counterstain | **Clear, unstained refractile halo** |
| **Welch Method** | Dark Blue | Dark Blue | **Pale Blue halo** |
| **M'Faydean Stain** | Clear / Light | Blue | **Amorphous purple material surrounding the bacilli** |

#### Uses
*   **Identification of Encapsulated Pathogens**: Crucial for the rapid presumptive diagnosis of encapsulated microorganisms in clinical specimens (e.g., detecting *[[Cryptococcus neoformans]]* directly in the cerebrospinal fluid of meningitis patients).
*   **Assessment of Virulence**: The capsule is a major virulence factor that protects the bacterium from [[Phagocytosis|phagocytosis]]. Demonstrating its presence helps assess the pathogenic potential of the isolate.
*   **Differentiation**: Helps differentiate between capsulated and non-capsulated strains of bacteria. 

*Mnemonic to remember medically important capsulated organisms:*
**"Some Killers Have Pretty Nice Capsules"**
*   **S** - *Streptococcus pneumoniae*
*   **K** - *Klebsiella pneumoniae*
*   **H** - *[[Haemophilus influenzae]]*
*   **P** - *[[Pseudomonas aeruginosa]]*
*   **N** - *[[Neisseria meningitidis]]*
*   **C** - *Cryptococcus neoformans* (Yeast) & *[[Clostridium perfringens]]*

*(Note: An alternative serological method to demonstrate the capsule is the Quellung reaction, where the addition of type-specific antisera causes apparent capsular swelling.)*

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
