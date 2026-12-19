---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 277
---

# Malate-Aspartate Shuttle System

The Malate-aspartate shuttle is a critical biochemical mechanism responsible for translocating the reducing equivalents of cytosolic [[NADH]] into the Mitochondrial matrix. Because the [[Inner Mitochondrial Membrane\|Inner mitochondrial membrane]] is strictly impermeable to NADH and NAD+, the electrons from cytosolic NADH (primarily generated during [[Glycolysis]]) must be "shuttled" across to enter the Electron Transport Chain for [[Adenosine Triphosphate|ATP]] generation.

#### Tissue Distribution
This shuttle system is highly active and predominantly operates in:
*   Liver
*   [[Kidney]]
*   [[Heart]] / [[Cardiac muscle]]

#### Key Components of the Shuttle
The shuttle relies on four major components (two enzymes and two membrane transporters) acting in both the cytosol and the mitochondria:

**Enzymes:**
1.  **Malate dehydrogenase (MDH):** Exists as both Cytosolic malate dehydrogenase and Mitochondrial malate dehydrogenase.
2.  **[[Aspartate transaminase|Aspartate aminotransferase]] (AST):** Exists as both Cytosolic aspartate aminotransferase and Mitochondrial aspartate aminotransferase.

**Transporters:**
1.  **Malate-alpha-ketoglutarate transporter:** An antiporter that moves malate into the matrix while moving alpha-ketoglutarate out.
2.  **Glutamate-aspartate transporter:** An antiporter that moves aspartate out into the cytosol while moving glutamate in.

> [!warning] Diagram Alert
> Flowchart showing the Malate-Aspartate Shuttle across the inner mitochondrial membrane, detailing the cyclic conversion of Oxaloacetate to Malate and Aspartate, along with the antiporter systems

#### Step-by-Step Mechanism
The shuttle operates through a continuous, cyclic transfer of molecules:

1.  **Cytosolic Reduction:** In the cytosol, NADH donates its electrons to [[Oxaloacetate]] to form Malate. This reaction is catalyzed by Cytosolic malate dehydrogenase.
2.  **Mitochondrial Entry:** Malate freely traverses the outer mitochondrial membrane and is transported across the inner membrane into the matrix via the Malate-alpha-ketoglutarate transporter. 
3.  **Mitochondrial Oxidation:** Inside the matrix, Malate is re-oxidized back to Oxaloacetate by Mitochondrial malate dehydrogenase. This reaction captures the electrons to reduce mitochondrial NAD+ into NADH, which can now directly enter [[Complex I]] of the Electron Transport Chain.
4.  **Transamination:** Because Oxaloacetate cannot cross the inner mitochondrial membrane to return to the cytosol, it must be converted into an amino acid. It undergoes a transamination reaction with [[Glutamic acid|Glutamate]] to form Aspartate and Alpha-ketoglutarate, catalyzed by Mitochondrial aspartate aminotransferase.
5.  **Cytosolic Return:** Aspartate is transported out of the mitochondria into the cytosol via the Glutamate-aspartate transporter. Simultaneously, Alpha-ketoglutarate exits via its own transporter.
6.  **Cycle Completion:** Once in the cytosol, Aspartate donates its amino group back to Alpha-ketoglutarate to reform Oxaloacetate and Glutamate, catalyzed by Cytosolic aspartate aminotransferase. The cycle is now ready to repeat.

> **Mnemonic for the Shuttle Cycle:**
> **O**ld **M**en **I**n **O**rlando **A**re **O**ut
> *   **O**xaloacetate -> **M**alate (goes **I**n)
> *   **O**xaloacetate -> **A**spartate (goes **O**ut)

#### Energetics and ATP Yield
*   The Malate-aspartate shuttle is highly energy-efficient.
*   Because it delivers electrons directly to Complex I (NADH-CoQ oxidoreductase) of the Electron Transport Chain, each cytosolic NADH oxidized yields **2.5 ATP** (historically documented as 3 ATP in older literature) via [[Oxidative phosphorylation]].

#### Comparison of NADH Shuttle Systems

| Feature | Malate-Aspartate Shuttle | Glycerol-3-Phosphate Shuttle |
| :--- | :--- | :--- |
| **Primary Tissues** | Liver, Kidney, Heart | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]], Brain |
| **Mitochondrial Acceptor** | NAD+ (Matrix) | FAD (Inner membrane) |
| **ETC Entry Point** | Complex I | [[Complex II]] / [[Coenzyme Q]] |
| **ATP Yield per NADH** | 2.5 ATP (or 3 ATP) | 1.5 ATP (or 2 ATP) |
| **Energy Efficiency** | High efficiency | Lower efficiency, but extremely fast |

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
