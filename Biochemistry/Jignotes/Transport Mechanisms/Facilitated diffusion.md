---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 43
---
### Facilitated Diffusion

Facilitated diffusion (also known as passive mediated transport) is a highly selective mechanism by which molecules move across a biological membrane down their concentration gradient (from an area of higher concentration to an area of lower concentration). Because the transported molecules are often polar or hydrophilic, they cannot easily pass through the hydrophobic core of the lipid bilayer and require a specific transport protein.

#### Core Characteristics
*   **Energy Independent:** The process does not require [[Adenosine Triphosphate|ATP]] or metabolic energy. It is strictly driven by the electrochemical gradient or concentration gradient.
*   **Protein Mediation:** Requires a specific carrier protein or channel protein. 
*   **Bidirectionality:** The transport can operate in both directions across the [[plasma membrane]], depending purely on where the solute concentration is higher. 
*   **Enhanced Speed:** The rate of diffusion is significantly faster compared to [[simple diffusion]]. 

#### Kinetics of Transport
Unlike simple diffusion, which has a linear relationship between solute concentration and transport rate, facilitated diffusion exhibits saturation kinetics similar to enzyme catalysis.
*   **Saturability:** There is a limited number of carrier proteins on the membrane. Once all carriers are bound to the solute, the transport reaches its maximal velocity (Vmax). 
*   **Transport constant ($K_t$):** Analogous to the Michaelis-Menten constant ($K_m$) in enzymology. It represents the solute concentration at which the transport rate is half of Vmax. 
*   **[[Sensitivity and Specificity|Specificity]]:** Each transport protein is highly specific for its target molecule or a group of closely related stereoisomers. 
*   **Hyperbolic substrate saturation curve:** Plotting transport rate against solute concentration yields a hyperbolic curve, leveling off as it approaches Vmax.

> [!warning] Diagram Alert
> hyperbolic curve comparing the linear rate of simple diffusion versus the saturable rate of facilitated diffusion

#### The Ping-Pong Mechanism
The movement of molecules via carrier proteins is best explained by the **Ping-pong mechanism**, which describes the reversible conformational changes of the transporter:
1.  **"Ping" State:** The carrier protein is open to the side of the [[cell membrane]] with the higher solute concentration. The solute binds to a highly specific binding site.
2.  **Conformational Change:** The binding of the solute induces a structural shift in the transport protein, effectively closing the initial opening.
3.  **"Pong" State:** The carrier opens to the opposite side of the plasma membrane (where the solute concentration is lower) and releases the solute. The carrier then reverts to its original conformation to repeat the cycle.

> [!warning] Diagram Alert
> ping pong mechanism showing a transport protein opening to the extracellular fluid binding a solute and changing shape to release it into the cytoplasm

#### Classic Example: The Glucose Transporter ([[GLUT]]) Family
One of the most biologically critical examples of facilitated diffusion is the cellular uptake of [[glucose]] and [[fructose]] mediated by the GLUT family. 

| Transporter Type | Primary Tissue Locations | Physiological Function & Characteristics |
| :--- | :--- | :--- |
| **[[Glucose Transporters\|GLUT-1]]** | Brain, placenta, kidneys, [[Red Cells\|erythrocytes]] (RBCs), colon | High affinity (low $K_m$). Responsible for basal glucose uptake. Operates near Vmax under normal conditions. |
| **GLUT-2** | Liver (sinusoidal cells), pancreatic beta cells, small intestine (basolateral side) | Low affinity (high $K_m$). Bi-directional. Allows rapid uptake after meals or rapid release during [[glycogenolysis]]. Acts as a glucose sensor in the [[pancreas]]. |
| **GLUT-3** | Neurons, placenta, kidneys | Lowest $K_m$ (highest affinity). Ensures glucose delivery to critical tissues even during severe [[Hypoglycemia in neonate\|hypoglycemia]]. |
| **GLUT-4** | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]], [[cardiac muscle]], adipose tissue | **[[Insulin]]-dependent.** Stored in intracellular vesicles and translocates to the plasma membrane only when insulin levels are high. |
| **GLUT-5** | Small intestine (luminal side), testes, sperm | Uniquely serves as the primary fructose transporter. |
| **GLUT-7** | Liver [[Cytoplasm and its organelles\|smooth endoplasmic reticulum]] (SER) | Transports glucose-6-phosphate to the SER for processing. |

> **ðŸ’¡ Mnemonic to remember the major GLUT transporters:**
> *   **1** is for **1st Rate Importance** ([[Red Cells|RBCs]] and Brain strictly need this to survive).
> *   **2** is for **2-Way Traffic** (Liver takes glucose in and puts it out; Pancreas senses it).
> *   **3** is for **Tree** (Tree-like Neurons).
> *   **4** is for **Four Limbs** (Skeletal muscle) and Fat (Adipose tissue).
> *   **5** is for **F**ive = **Fructose**.

#### Clinical Correlation
*   **[[Type 1 Diabetes Mellitus]]:** Patients lack sufficient insulin production from the pancreas. As a result, GLUT-4 transporters remain sequestered in intracellular vesicles rather than moving to the plasma membrane of skeletal muscle and adipose tissue. This failure in facilitated diffusion leads to severe [[Diabetes Mellitus|hyperglycemia]] and metabolic shifts toward lipid oxidation and [[Metabolic Acidosis|ketoacidosis]].
*   **Renal Glycosuria:** Defects in facilitated diffusion or [[secondary active transport]] mechanisms within the renal tubules can lead to the inappropriate spilling of glucose or [[amino acids]] into the urine despite normal blood concentrations.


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
