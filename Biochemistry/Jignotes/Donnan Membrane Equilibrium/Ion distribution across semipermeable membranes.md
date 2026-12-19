---
status: pending
tags: []
subject: Biochemistry
topic: Donnan Membrane Equilibrium
up: 22
---

# Ion distribution across semipermeable membranes

### Definition and Core Concept
The Gibbs-Donnan membrane equilibrium (or simply [[Donnan effect]]) describes the unequal distribution of permeable ions across a semipermeable membrane when one of the compartments contains impermeable, charged molecules (such as negatively charged [[plasma proteins]]).

Because the large, non-diffusible ions cannot cross the membrane, they alter the diffusion of the smaller, diffusible ions, pulling oppositely charged ions toward their compartment and repelling similarly charged ions. 

### Mechanism of Ion Distribution
To understand the Donnan membrane equilibrium, consider two fluid compartments (Compartment A and Compartment B) separated by a semipermeable membrane. 

*   **Initial State:**
    *   **Compartment A** contains sodium proteinate ($NaPr$), which dissociates into $Na^+$ (diffusible cation) and $Pr^-$ (non-diffusible protein anion).
    *   **Compartment B** contains sodium chloride ($NaCl$), which dissociates into $Na^+$ and $Cl^-$ (both diffusible).
*   **The Shift:**
    *   Because $Cl^-$ is absent in Compartment A, it diffuses from B to A down its concentration gradient. 
    *   To maintain electrical neutrality, positively charged $Na^+$ must follow $Cl^-$ from B to A. 

> [!warning] Diagram Alert
> Two compartments separated by a semipermeable membrane showing Side A with Na+ and Pr- and Side B with Na+ and Cl- initially, followed by the shift of Na+ and Cl- from Side B to Side A until equilibrium is reached

### The Three Rules of Donnan Equilibrium
When the system reaches thermodynamic equilibrium, three mathematical rules are strictly satisfied:

**1. Equality of Ion Products**
The product of the diffusible electrolytes in both compartments must be exactly equal.
*   **$[Na^+]_A \times [Cl^-]_A = [Na^+]_B \times [Cl^-]_B$**

**2. Maintenance of Electrical Neutrality**
The total number of cations must equal the total number of anions within each separate compartment.
*   **Compartment A:** $[Na^+]_A = [Pr^-]_A + [Cl^-]_A$
*   **Compartment B:** $[Na^+]_B = [Cl^-]_B$

**3. Unequal Total Concentration (Osmotic Imbalance)**
The total concentration of diffusible plus non-diffusible ions will always be strictly greater on the side containing the non-diffusible ion.
*   $[Na^+]_A > [Na^+]_B$ (Diffusible cations are higher on the protein side).
*   $[Cl^-]_A < [Cl^-]_B$ (Diffusible anions are lower on the protein side).

### Biological and Clinical Applications

The Donnan membrane equilibrium dictates the physiological differences between our major body fluid compartments and drives several vital bodily functions:

| Application | Biochemical Consequence & Mechanism |
| :--- | :--- |
| **Colloidal Osmotic Pressure (Oncotic Pressure)** | The total concentration of solutes in [[Blood\|blood plasma]] is greater than in the [[Chemical acid-base buffer systems\|interstitial fluid]] because of plasma proteins (primarily [[albumin]]). This higher concentration creates an osmotic gradient that holds water inside the blood vessels, generating an oncotic pressure of ~25 mm Hg. |
| **Formation of [[Edema]]** | Pathological drops in plasma proteins (e.g., [[Kwashiorkor]], [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]], or [[Primary Biliary Cirrhosis\|liver cirrhosis]]) reduce the Donnan-effect-driven osmotic pull. Fluid escapes into tissue spaces, causing edema. |
| **Plasma vs. Interstitial Fluid (ISF)** | [[Lymph]] and ISF have a lower concentration of cations ($Na^+$, $K^+$) and a higher concentration of anions ($Cl^-$) compared to plasma, solely due to the higher protein content inside blood vessels. |
| **[[Chloride Shift]] (Hamburger Phenomenon)** | The Donnan effect explains why the $Cl^-$ concentration inside [[Red Cells\|erythrocytes]] is only about 1/4th of its concentration in the surrounding plasma. |
| **[[Resting Membrane Potential]]** | The uneven distribution of $Cl^-$, $Na^+$, and $K^+$ across the [[cell membrane]] (driven in part by intracellular proteins) contributes significantly to establishing the electronegative resting potential (e.g., -90 mV) of cells. |
| **[[Measurement of GFR\|Glomerular Filtration]]** | The glomerular filtrate has slightly higher $Cl^-$ and slightly lower $Na^+$ and $K^+$ compared to plasma, as it represents a protein-free ultrafiltrate shaped by the Donnan equilibrium. |
| **Hemodialysis** | The Gibbs-Donnan effect forms the basic biophysical principle used in the artificial purification of blood via dialysis for patients with [[Acute renal failure\|renal failure]]. |

> **Mnemonic for Donnan Equilibrium Applications:**
> Think of **"CORE"** to remember why this equilibrium matters:
> *   **C**hloride Shift (RBCs vs. Plasma)
> *   **O**smotic Pressure (Maintains plasma volume)
> *   **R**esting Membrane Potential (Unequal ion distribution)
> *   **E**dema / Excretion (Filtration in kidneys and tissue fluid balance)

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
