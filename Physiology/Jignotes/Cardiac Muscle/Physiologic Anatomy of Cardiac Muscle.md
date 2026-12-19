---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 135
---

# Physiologic Anatomy of Cardiac Muscle

### Types of Cardiac Muscle
The heart is composed of three major types of cardiac muscle, which function together to ensure effective pumping of blood:
*   **Atrial muscle** and **Ventricular muscle**: These contract in a manner similar to skeletal muscle, but the duration of their contraction is significantly longer. 
*   **Specialized excitatory and conductive muscle fibers**: These fibers contract feebly because they contain very few contractile fibrils. Instead, they exhibit automatic, rhythmical electrical discharge (forming [[Action Potential|action potentials]]) or specialize in the rapid conduction of these electrical signals throughout the heart.

### Microscopic Anatomy and Histology
The structure of cardiac muscle cells (cardiomyocytes) is highly specialized to meet the continuous, lifelong mechanical demands of the heart.
*   **Cellular Dimensions:** Cardiac muscle cells are much smaller than skeletal muscle fibers, typically measuring about 10 µm in diameter and 100 µm in length. 
*   **Cellular Arrangement:** The fibers are arranged in a branching latticework pattern where cells divide, recombine, and spread out. 
*   **Nucleation:** Each cell typically has a single, centrally placed [[nucleus]].
*   **Striations:** Like skeletal muscle, cardiac muscle is a striated muscle. The dark and light bands result from the highly organized arrangement of [[actin]] and [[myosin]] filaments within the sarcomere, which is the fundamental contractile unit. 

> [!warning] Diagram Alert
> Histological structure of cardiac muscle showing branching fibers, centrally placed nuclei, intercalated discs, and sarcomere components

### Intercalated Discs and the Functional Syncytium
The defining structural characteristic of cardiac muscle is the presence of dark-staining transverse bands called [[intercalated discs]]. These are specialized cell membranes that physically and electrically connect adjacent cardiac muscle cells in series and parallel.

The intercalated discs consist of two main types of functional connections:
1.  **Mechanical Junctions:** Structures such as the fascia adherens and desmosomes firmly bind the cells together, preventing the muscle fibers from pulling apart during the mechanical stress of vigorous contraction.
2.  **Electrical Connections:** The discs contain numerous [[gap junctions]] (composed of connexin proteins), which are highly permeable communicating channels. These allow the rapid diffusion of ions and the nearly instantaneous spread of action potentials from one cell to the next.

*Mnemonic:* To remember the components of intercalated discs, think **FGD** (Fibers Grip and Depolarize): **F**ascia adherens, **G**ap junctions, **D**esmosomes.

Because of this seamless electrical coupling, the cardiac tissue functions as an **electrical and mechanical syncytium**. When a single pacemaker cell spontaneously depolarizes, the action potential spreads synchronously throughout the entire muscle mass.

#### The Two Syncytia of the Heart
The heart does not function as a single, continuous syncytium. Instead, it is divided into two distinct functional units:
*   **Atrial syncytium**: Constituting the muscular walls of the two atria.
*   **Ventricular syncytium**: Constituting the muscular walls of the two ventricles.

These two syncytia are completely separated by a band of fibrous tissue known as the atrioventricular ring (or A-V fibrous ring). Electrical impulses cannot pass directly through this fibrous tissue; they must be routed exclusively through a specialized conductive pathway called the A-V bundle (Bundle of His). This division is physiologically crucial because it enforces a delay (the [[AV nodal delay]]), allowing the atria to contract a short time ahead of the ventricles, thereby serving as effective primer pumps for ventricular filling.

### Intracellular Organelles and Sarcotubular System
To sustain continuous aerobic metabolism and excitation-contraction coupling, cardiac intracellular anatomy is uniquely adapted:
*   **[[Mitochondria]]:** Because cardiac muscle must contract repetitively for a lifetime, it requires a continuous supply of oxygen and ATP. Consequently, cardiac myocytes are extremely rich in mitochondria, which occupy up to 30% of the total intracellular volume, granting the heart exceptional oxidative capacity.
*   **[[Transverse tubules]] (T-tubules):** The [[sarcolemma]] invaginates to form T-tubules that carry surface action potentials deep into the cell. *Unlike in mammalian skeletal muscle (where T-tubules are located at the A-I junctions), cardiac T-tubules are positioned precisely at the Z lines*.
*   **Sarcoplasmic reticulum (SR):** The internal calcium storage network is less dense and not as well-developed as it is in skeletal muscle. The terminal cisternae of the SR abut the T-tubules to form a diad rather than a triad. The entry of extracellular calcium through voltage-gated calcium channels in the T-tubules is required to trigger the release of larger amounts of calcium from the SR—a mechanism known as calcium-induced calcium release.

### Comparison of Cardiac and Skeletal Muscle Anatomy

| Feature | Cardiac Muscle | Skeletal Muscle |
| :--- | :--- | :--- |
| **Cell Size & Shape** | Small (10x100 µm), branching fibers | Large, long, cylindrical fibers |
| **Nucleus** | Single, centrally located | Multinucleated, peripherally located |
| **Intercalated Discs** | Present (contains gap junctions) | Absent |
| **Tissue Coupling** | Functional syncytium | Independent [[motor units]] |
| **T-tubule Location** | At the Z lines | At the A-I junction |
| **Sarcoplasmic Reticulum** | Less well developed; forms diad | Highly developed; forms triad |
| **Mitochondrial Density** | Very high (~30% of volume) | Lower (varies by fiber type) |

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
