---
status: pending
tags: []
subject: Biochemistry
topic: Donnan Membrane Equilibrium
up: 21
---

# Gibbs-Donnan membrane equilibrium concept

### **Definition & Basic Concept**
The Gibbs-Donnan membrane equilibrium (or simply [[Donnan effect]]) describes the unequal distribution of permeable ions across a semipermeable membrane when at least one impermeable (non-diffusible) ion is present on one side of the membrane. 

In biological systems, the membrane is typically the [[cell membrane]] or capillary endothelium, and the impermeable ions are usually large, negatively charged intracellular proteins or [[plasma proteins]] (represented as Pr⁻). Because these large molecules cannot cross the membrane, they significantly alter the distribution of smaller, diffusible ions (like Na⁺, K⁺, and Cl⁻) to maintain thermodynamic and electrical balance.

### **Mechanism of Donnan Equilibrium**
Imagine two fluid compartments (Compartment I and Compartment II) separated by a semipermeable membrane.
*   **Compartment I (Intracellular/Plasma):** Contains a non-diffusible polyanion like sodium proteinate (Na⁺ and Pr⁻).
*   **Compartment II (Extracellular/Interstitial):** Contains a diffusible salt like sodium chloride (Na⁺ and Cl⁻).

Since the membrane is permeable to Na⁺ and Cl⁻, they will diffuse down their concentration gradients. Cl⁻ diffuses from Compartment II to Compartment I. To maintain electrical neutrality, Na⁺ follows Cl⁻ into Compartment I. 

> [!warning] Diagram Alert
> representation of Gibbs Donnan membrane equilibrium with two compartments showing sodium chloride and proteinate distribution before and after equilibrium

At equilibrium, the system perfectly balances two major physiological rules:
1.  **Product Rule (Donnan's Equation):** The product of the diffusible ions in one compartment equals the product of the diffusible ions in the other compartment.
    *   **[Na⁺]₁ × [Cl⁻]₁ = [Na⁺]₂ × [Cl⁻]₂**
2.  **Electrical Neutrality:** The sum of the positive charges must equal the sum of the negative charges within *each separate compartment*.
    *   *In Compartment I:* **[Na⁺]₁ = [Cl⁻]₁ + [Pr⁻]₁** (Cations = Diffusible Anions + Non-diffusible Anions)
    *   *In Compartment II:* **[Na⁺]₂ = [Cl⁻]₂** (Cations = Diffusible Anions)

### **Salient Features & Mathematical Outcomes**
Because the non-diffusible protein anions (Pr⁻) take up a portion of the negative charge requirement in Compartment I, the following ionic shifts occur:
*   **Accumulation of Diffusible Cations:** The concentration of oppositely charged diffusible ions (Na⁺) is *greater* on the side containing the non-diffusible ion (Pr⁻).  *(i.e., Na⁺₁ > Na⁺₂)*
*   **Repulsion of Diffusible Anions:** The concentration of similarly charged diffusible ions (Cl⁻) is *lower* on the side containing the non-diffusible ion. *(i.e., Cl⁻₁ < Cl⁻₂)*
*   **Increased Osmotic Pressure:** The *total* concentration of all ions (both diffusible and non-diffusible) is higher on the side containing the non-diffusible protein. This creates a powerful osmotic gradient that draws water into the compartment.

### **Summary of Ion Distribution at Equilibrium**

| Parameter | Compartment I (Contains [[Protein\|Proteins]]) | Compartment II (Protein-Free) |
| :--- | :--- | :--- |
| **Total Diffusible Cations (Na⁺)** | Higher | Lower |
| **Total Diffusible Anions (Cl⁻)** | Lower | Higher |
| **Non-diffusible Ions (Pr⁻)** | Present | Absent |
| **Total Ion Concentration** | Higher | Lower |
| **Osmotic Pressure** | Higher | Lower |

### **Biomedical & Clinical Applications**
The principles of the Gibbs-Donnan membrane equilibrium govern major physiological fluid shifts and maintain homeostasis across various compartments of the human body. 

1.  **Generation of Colloid Osmotic Pressure (Oncotic Pressure):**
    *   The unequal distribution of ions forces more Na⁺ to remain in the [[Blood|blood plasma]] to balance negatively charged [[Albumin\|plasma albumin]]. 
    *   This high total ionic concentration in the plasma generates the colloid osmotic pressure (oncotic pressure), which counteracts capillary hydrostatic pressure and prevents fluid from leaking into tissue spaces (thus preventing [[edema]]).
2.  **Composition of Biological Fluids:**
    *   **[[Extracellular fluid|Interstitial fluid]] and [[lymph]]:** These have lower concentrations of inorganic cations (Na⁺, K⁺) and higher concentrations of anions (Cl⁻) compared to plasma, solely because they lack high protein content.
    *   **[[Cerebrospinal fluid]] (CSF) & Glomerular filtrate:** Have slightly higher Cl⁻ concentrations and slightly lower Na⁺/K⁺ concentrations than blood plasma.
3.  **[[Chloride Shift]] (Hamburger phenomenon):**
    *   Due to the Donnan effect, the Cl⁻ concentration inside [[Red Cells|erythrocytes]] is only about 1/4th of its concentration in the plasma. This dynamic allows for the rapid exchange of HCO₃⁻ and Cl⁻ across the red blood cell membrane during carbon dioxide transport.
4.  **[[Resting Membrane Potential]]:**
    *   The unequal distribution of ions across the cell membrane (especially Na⁺, K⁺, and Cl⁻) contributes significantly to establishing the transmembrane resting potential (e.g., -90 mV in muscle cells).
5.  **Lower pH of Erythrocytes:**
    *   The Donnan effect favors the retention of H⁺ ions inside the red blood cells, making the internal pH of erythrocytes slightly lower (more acidic) than that of the surrounding blood plasma.
6.  **Therapeutic Hemodialysis:**
    *   The laws of Donnan equilibrium serve as the foundational principle for artificial [[dialysis]] utilized in patients with [[acute renal failure]] or [[chronic kidney disease]]. It dictates how toxins diffuse out of the blood while vital plasma proteins are retained.

### **Mnemonic**
To remember the core concepts of the equilibrium, think of **D.O.N.N.A.N.**:
*   **D**istribution of ions is unequal.
*   **O**smotic pressure is heavily influenced.
*   **N**eutrality (electrical) is perfectly maintained per compartment.
*   **N**on-diffusible ions (like proteins) drive the process.
*   **A**nions (diffusible) move *away* from non-diffusible anions.
*   **N**et product of diffusible ions is strictly equal on both sides.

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
