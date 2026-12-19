---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 282
---

# NADH

### Overview of NADH 
NADH (Reduced Nicotinamide Adenine Dinucleotide) is an energy-rich electron-carrying coenzyme derived from [[Vitamin B3|Niacin]] (Vitamin B3). It plays a central role as a crucial electron donor in the Electron Transport Chain (ETC) to drive [[Oxidative Phosphorylation\|oxidative phosphorylation]] and ATP synthesis.

### Sources of NADH in Metabolism
NADH is generated through the oxidation of nutrient fuels (carbohydrates, lipids, and amino acids) in various cellular compartments. 

**Major NADH-Generating Pathways:**
*   **[[Glycolysis]] (Cytosol):** Conversion of Glyceraldehyde-3-phosphate to 1,3-Bisphosphoglycerate by *Glyceraldehyde-3-phosphate dehydrogenase*.
*   **[[Pyruvate Dehydrogenase Complex]] (Mitochondrial Matrix):** Oxidative decarboxylation of Pyruvate to Acetyl-CoA.
*   **[[Citric Acid Cycle|TCA Cycle]] (Mitochondrial Matrix):** 
    *   Isocitrate $\rightarrow$ $\alpha$-Ketoglutarate (*[[Isocitrate dehydrogenase]]*)
    *   $\alpha$-Ketoglutarate $\rightarrow$ Succinyl-CoA (*[[alpha-ketoglutarate dehydrogenase]]*)
    *   Malate $\rightarrow$ Oxaloacetate (*Malate dehydrogenase*)
*   **[[Beta-oxidation of fatty acids]] (Mitochondrial Matrix):** Conversion of L-$\beta$-Hydroxyacyl CoA to $\beta$-Ketoacyl CoA (*beta-hydroxyacyl-CoA dehydrogenase*).

### Role of NADH in the Electron Transport Chain
The Electron Transport Chain is located in the [[ATP Synthase|inner mitochondrial membrane]]. NADH transfers its electrons to the ETC, initiating a cascade of redox reactions that power the pumping of protons ($H^+$).

#### 1. Entry at Complex I
*   NADH is oxidized back to $NAD^+$ exclusively at **[[Complex I]]** (also known as NADH-CoQ reductase or NADH dehydrogenase complex).
*   It donates a pair of electrons and one hydrogen ion (effectively a hydride ion, $H^-$) to the prosthetic group **Flavin Mononucleotide** (FMN), converting it to $FMNH_2$.

#### 2. Electron Flow 
*   Electrons travel through Complex I in the following specific sequence:
    **NADH $\rightarrow$ FMN $\rightarrow$ Iron-sulfur clusters (Fe-S) $\rightarrow$ [[Coenzyme Q]] (Ubiquinone)**
*   The final electron acceptor in this complex is Coenzyme Q, which becomes reduced to Ubiquinol ($QH_2$) and carries the electrons to [[Complex III]].

#### 3. Proton Pumping and Energetics
*   The transfer of electrons from NADH to Coenzyme Q releases a large amount of free energy (approx. -12 kcal/mol).
*   This energy is utilized by Complex I to pump **4 protons ($H^+$)** from the mitochondrial matrix into the intermembrane space, contributing to the [[proton motive force]].

> [!warning] Diagram Alert
> flow of electrons from NADH through Complex I featuring FMN, Fe-S clusters, to Coenzyme Q, alongside the pumping of 4 H+ across the inner mitochondrial membrane

### Energetic Yield (P:O Ratio)
*   The oxidation of one molecule of NADH through the entire Electron Transport Chain (Complexes I, III, and IV) pumps a total of 10 protons (4 from Complex I, 4 from Complex III, 2 from Complex IV).
*   This proton gradient drives ATP synthase (Complex V).
*   **Current ATP Yield:** **2.5 ATP** per molecule of mitochondrial NADH oxidized. *(Historically taught as 3 ATP)*.

### Transport of Cytosolic NADH: Shuttle Systems
The inner mitochondrial membrane is completely impermeable to NADH. Therefore, the NADH generated in the cytosol (e.g., during glycolysis) cannot directly enter the mitochondria to be oxidized. Instead, its reducing equivalents (electrons) are transferred inward via **shuttle systems**.

| Feature | Malate-Aspartate Shuttle | Glycerol-3-Phosphate Shuttle |
| :--- | :--- | :--- |
| **Primary Tissues** | Liver, [[Kidney]], [[Heart]] | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]], Brain |
| **Mechanism** | Cytosolic NADH reduces oxaloacetate to malate, which enters mitochondria. Malate is re-oxidized to oxaloacetate, regenerating NADH inside the matrix. | Cytosolic NADH reduces DHAP to glycerol-3-phosphate, which transfers electrons to mitochondrial FAD, forming $FADH_2$. |
| **Electron Acceptor in Matrix** | Mitochondrial $NAD^+$ $\rightarrow$ **NADH** | Mitochondrial $FAD$ $\rightarrow$ **$FADH_2$** |
| **Point of Entry into ETC** | Complex I | [[Complex II]] / Coenzyme Q |
| **ATP Yield per Cytosolic NADH**| **2.5 ATP** | **1.5 ATP** |

*Mnemonic for Shuttles:* **M**alate-Aspartate shuttle gives **M**ore ATP (2.5) and is found in **M**ajor organs (Liver/Heart). **G**lycerol-3-Phosphate shuttle gives less ATP (1.5) and is found in **G**luteus (Skeletal Muscle) and gray matter (Brain).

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
