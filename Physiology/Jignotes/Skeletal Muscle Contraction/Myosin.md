---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 82
---
# Myosin

### Structure and Composition of Myosin

Myosin-II is the principal contractile protein that makes up the thick filaments in skeletal muscle. It is a large, complex motor protein responsible for converting chemical energy into mechanical work during muscle contraction.

**Molecular Profile:**
*   **Molecular Weight:** Approximately 480,000 Da.
*   **Polypeptide Chains:** Each myosin molecule is a hexamer composed of 6 polypeptide chains: 
    *   **2 Heavy chains** (MW ~200,000 each).
    *   **4 Light chains** (MW ~20,000 each).

#### Structural Regions of a Single Myosin Molecule
1.  **Myosin Tail**: Formed by the two intertwined heavy chains wrapping spirally around each other in an $\alpha$-helical configuration to form a rigid double helix.
2.  **Hinge Region (Neck)**: Flexible points within the molecule that allow the head to pivot or extend outward. There are two hinges: one where the arm leaves the body, and one where the head attaches to the arm.
3.  **Globular Heads**: The N-terminal ends of the two heavy chains fold bilaterally into two distinct myosin heads.
    *   **Light chains**: Four light chains are embedded within the myosin heads (two per head) to help control the head's function during contraction.
        *   *Essential light chains*: Crucial for maintaining the myosin ATPase activity of the head.
        *   *Regulatory light chains*: Can be phosphorylated (by [[myosin light chain kinase]]) to modulate the interaction of myosin with [[actin]].

> **Mnemonic:** 
> To remember the composition of a single Myosin molecule, think **"2 Heavy Hippos, 4 Light Llamas"**:
> **2 Heavy** chains (forming the tail and heads)
> **4 Light** chains (sitting on the heads to regulate/provide ATPase function)

---

### Organization of the Thick Filament

A single thick filament is formed by the tail-to-tail polymerization of 200 or more individual myosin molecules. 

*   **Filament Body**: The tails of the myosin molecules bundle together to form the central shaft or body of the thick filament.
*   **Bipolar Orientation**: Myosin molecules extend from the center of the sarcomere outward, creating a bipolar array. This allows the heads to pull the thin filaments toward the M line during contraction.
*   **Cross-bridges**: Part of the myosin body extends laterally along with the head to form an arm. The protruding arm and the globular head together are referred to as a cross-bridge. These cross-bridges protrude at regular intervals around the filament in a helical array, except in the very center of the filament (the bare zone/H band).

> [!warning] Diagram Alert
> Structure of a single myosin molecule and its assembly into a bipolar thick filament showing protruding cross bridges

---

### Functional Properties in Muscle Contraction

The myosin head contains two critical active sites that drive the sliding filament mechanism of contraction:

1.  **Actin-binding site**: Allows the myosin head to physically attach to the exposed active sites on the F-actin strands of the thin filament.
2.  **ATP-catalytic site**: The myosin head functions as a myosin ATPase enzyme. It cleaves [[Adenosine Triphosphate|ATP]] into [[Adenosine Diphosphate\|ADP]] and inorganic phosphate ($P_i$). The energy released from this high-energy phosphate bond is used to "cock" the head into its energized resting state and subsequently execute the power stroke to drag the actin filament. 

> [!warning] Diagram Alert
> The cross-bridge cycle showing myosin head attachment, power stroke, detachment, and ATP-dependent recocking

---

### Myosin Isoforms and Muscle Fiber Types

Skeletal muscle fibers are highly heterogeneous. The speed at which a muscle fiber contracts is directly dictated by the specific myosin heavy chain isoform it expresses, which determines its inherent myosin ATPase activity.

| Muscle Fiber Type | Myosin Isoform | Myosin ATPase Activity | Contraction Speed | Fatigability |
| :--- | :--- | :--- | :--- | :--- |
| **Type I (Slow-twitch fibers)** | Type I myosin heavy chain | Low (hydrolyzes ATP slowly) | Slow | Low (Fatigue-resistant) |
| **Type IIa (Fast-oxidative fibers)** | Type IIa myosin heavy chain | High (hydrolyzes ATP quickly) | Fast | Intermediate |
| **Type IIb/IIx (Fast-glycolytic fibers)** | Type IIb/IIx myosin heavy chain | Very High | Very Fast | High (Easily fatigued) |

*(Note: Humans primarily express Type I, IIa, and IIx isoforms, while Type IIb is predominantly found in smaller mammals like rats and rabbits.)*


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
