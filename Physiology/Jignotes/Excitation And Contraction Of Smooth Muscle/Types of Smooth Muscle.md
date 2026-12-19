---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 119
---

# Types of Smooth Muscle

Based on physical dimensions, organization into bundles, response to stimuli, and characteristics of innervation, smooth muscle is broadly divided into two major types: **[[Neuromuscular Junctions of Smooth Muscle#Multi-Unit Smooth Muscle|multi-unit smooth muscle]]** and **unitary smooth muscle** (also known as single-unit or visceral smooth muscle).

> [!warning] Diagram Alert
> comparison of the arrangement and innervation of multi-unit versus unitary smooth muscle fibers

### 1. Multi-Unit Smooth Muscle
This type is composed of discrete, separate, and independent smooth muscle fibers. 

*   **Structure & Organization:** Each fiber operates independently of the others. The outer surfaces of these fibers are covered by a thin layer of basement membrane-like substance (a mixture of fine collagen and glycoprotein) that electrically insulates the separate fibers from one another.
*   **Coupling:** They lack [[gap junctions]], meaning there is no electrical coupling between adjacent cells. They do *not* act as a functional syncytium.
*   **Innervation & Control:** Control is exerted almost entirely by nerve signals from the [[autonomic nervous system]]. Each fiber is often innervated by a single nerve ending, similar to skeletal muscle. 
*   **Electrical Activity:** True [[Action Potential|action potentials]] do not normally develop because the individual fibers are too small to generate a self-propagating action potential. Instead, neurotransmitters (like [[acetylcholine]] or [[norepinephrine]]) cause a local depolarization called a **junctional potential**, which spreads electrotonically over the entire fiber to elicit contraction.
*   **Locations:**
    *   *Mnemonic to remember locations:* **Multi Cops Patrol In Vans** 
        *   **C** = [[Uveal Tract#Ciliary Muscle|Ciliary muscle]] of the eye
        *   **P** = Piloerector muscles (causes hair erection)
        *   **I** = Iris muscle of the eye
        *   **V** = Vas deferens

### 2. Unitary Smooth Muscle (Single-Unit / Visceral)
The term "unitary" refers to a mass of hundreds to thousands of smooth muscle fibers that contract together as a single unit.

*   **Structure & Organization:** The fibers are usually arranged in sheets or bundles. 
*   **Coupling:** The cell membranes are joined by numerous **gap junctions**. These specialized junctions allow for the low-resistance movement of ions from one cell to the next.
*   **Syncytial Property:** Because of the extensive gap junctions, action potentials can travel from one fiber to the next, causing the entire muscle mass to contract together. Thus, it functions as a **functional syncytium**.
*   **Innervation & Control:** While modulated by the autonomic nervous system, a major share of control is exerted by non-nervous stimuli (e.g., hormones, local tissue factors, stretch). 
*   **Electrical Activity:** Highly capable of inherent, spontaneous electrical activity. It exhibits characteristic slow wave potentials (basal electrical rhythm) that can bring the membrane to threshold and trigger action potentials (spike potentials or action potentials with plateaus).
*   **Locations:** Found in the walls of most hollow viscera, earning it the name visceral smooth muscle.
    *   [[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal tract]]
    *   Bile ducts
    *   [[Ureters]]
    *   [[Uterus]]
    *   Many [[blood vessels]]

---

### Comparison of Smooth Muscle Types

| Feature | Multi-Unit Smooth Muscle | Unitary Smooth Muscle |
| :--- | :--- | :--- |
| **Fiber Arrangement** | Discrete, independent fibers | Organized in sheets or bundles |
| **Gap Junctions** | Absent or extremely rare | Abundant |
| **Syncytial Function** | No | Yes (functional syncytium) |
| **Primary Control** | Neural (autonomic nervous system) | Myogenic (inherent), hormonal, stretch, neural |
| **Spontaneous Activity** | Absent | Present (via pacemaker potentials / slow waves) |
| **Response to Denervation**| Atrophy or loss of function | Maintains inherent tone and rhythmicity |
| **Electrical Excitation** | Junctional potentials (local depolarization) | Action potentials (spikes or plateaus) |

---

### Neuromuscular Junctions of Smooth Muscle

Unlike skeletal muscle, smooth muscle does not contain highly structured motor end plates. 

*   **Diffuse Junctions:** The autonomic nerve fibers that innervate smooth muscle generally branch diffusely on top of a sheet of muscle fibers. They secrete their neurotransmitter into the matrix coating of the smooth muscle, often a few nanometers to micrometers away from the cells.
*   **Varicosities:** The fine terminal axons do not have typical branching end feet. Instead, they possess multiple bulbous enlargements called varicosities distributed along their axes.
*   **Synaptic Vesicles:** The varicosities contain synaptic vesicles that store neurotransmitters (either acetylcholine or norepinephrine, depending on the autonomic branch). 
*   **Layer Innervation:** In unitary smooth muscle consisting of many layers, the nerve fibers often innervate only the outer layer. Muscle excitation then travels from this outer layer to the inner layers via action potential conduction through gap junctions.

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
