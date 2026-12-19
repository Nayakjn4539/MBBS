---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 84
---

# Skeletal Muscle

### General Characteristics
Skeletal muscle is a specialized form of striated muscle tissue that is under voluntary control and is primarily responsible for the movement of the skeleton. 
*   **Embryology:** Derived predominantly from the mesoderm.
*   **Innervation:** Supplied by somatic nerves.
*   **Regeneration:** Has limited regenerative capacity through the activity of satellite cells. If large regions are damaged, missing tissue is replaced by [[connective tissue]], leading to fibrosis.

### Microscopic Features (Light Microscopy)
When viewed under a light microscope, individual myocytes display classical features that differentiate them from cardiac and smooth muscles:
*   **Shape and Size:** Muscle fibers are long, unbranched, and cylindrical. They can vary significantly in length (from a few millimeters to a meter) and diameter.
*   **Nuclei:** Each muscle fiber represents a multinucleated syncytium. The nuclei are flattened, elongated, and strictly located at the periphery of the cell, just beneath the [[sarcolemma]].
*   **Striations:** Fibers exhibit prominent transverse striations consisting of alternating dark and light bands running perpendicular to the long axis of the fiber.

> [!warning] Diagram Alert
> Light microscopic view of longitudinal and transverse sections of skeletal muscle fibers showing peripheral nuclei and transverse striations

### Connective Tissue Framework
Individual muscle fibers are organized into functional bundles and entire muscles via a hierarchical connective tissue framework. This framework allows for the passage of blood vessels and nerves.
*   **Endomysium:** A delicate layer of reticular fibers that surrounds each individual muscle fiber.
*   **Perimysium:** A stronger connective tissue layer that surrounds a bundle of muscle fibers, forming a fasciculus (or fascicle).
*   **Epimysium:** The outermost dense connective tissue sheath covering the entire gross muscle.

### Ultrastructure and the Sarcomere (Electron Microscopy)
The cytoplasm of the muscle fiber is termed the sarcoplasm, and its plasma membrane is the sarcolemma. The sarcoplasm is densely packed with myofibrils, which are the structural and functional subunits of the cell.

#### Banding Pattern
The alternating light and dark bands seen on microscopy are due to the highly organized overlapping of thick and thin filaments:
*   **A-band (Anisotropic band):** The dark band containing both thick and thin filaments. It refracts polarized light.
*   **I-band (Isotropic band):** The light band containing *only* thin filaments.
*   **Z-line:** A dark transverse line bisecting the I-band.
*   **H-band (H-zone):** A narrow, lighter zone located in the exact center of the A-band, containing *only* thick filaments.
*   **M-line:** A central dense line that bisects the H-band.

#### The Sarcomere
*   The sarcomere is the basic contractile unit of the muscle fiber.
*   It is defined as the segment of a myofibril situated between two adjacent **Z-lines**.
*   The average length of a resting sarcomere is 2–3 µm.

#### Contractile Filaments
*   **Thick filaments:** Composed primarily of the protein myosin II. Each myosin molecule consists of two heavy polypeptide chains (featuring globular heads acting as a motor domain) and four light chains.
*   **Thin filaments:** Composed of F-actin (a polymer of G-actin), [[tropomyosin]] (which covers the myosin-binding sites), and the [[troponin]] complex (TnC, TnI, and TnT).

### Sarcoplasmic Reticulum and T-Tubule System
To facilitate rapid and uniform muscle contraction, skeletal muscle possesses a highly specialized membranous system:
*   **T-tubules (Transverse tubules):** Deep invaginations of the sarcolemma that penetrate into the sarcoplasm.
*   **Sarcoplasmic reticulum:** The specialized smooth endoplasmic reticulum of muscle cells, serving as a reservoir for calcium ions. 
*   **The Triad:** Formed by one T-tubule flanked by two terminal cisternae of the sarcoplasmic reticulum. In skeletal muscle, triads are characteristically located at the **A-I junction**.

> [!warning] Diagram Alert
> Ultrastructure of a sarcomere showing the arrangement of thick and thin filaments, Z-lines, A-band, I-band, H-zone, and the Triad system at the A-I junction

### Classification of Skeletal Muscle Fibers
Based on their physiological properties, myoglobin content, and mitochondrial density, skeletal muscle fibers are divided into three main types:

| Feature | Type I Fibers (Red Fibers) | Type IIa Fibers (Intermediate) | Type IIb Fibers (White Fibers) |
| :--- | :--- | :--- | :--- |
| **Alternative Name** | Slow oxidative fibers | Fast oxidative fibers | Fast glycolytic fibers |
| **Myoglobin Content** | High (Red appearance) | High | Low (White appearance) |
| **Mitochondria** | Numerous | Abundant | Few |
| **Metabolism** | Aerobic oxidation | Anaerobic glycolysis & oxidative | Anaerobic glycolysis |
| **Glycogen Content** | Low | High | High |
| **Fatigue Resistance** | Highly resistant | Moderately resistant | Rapidly fatigued |
| **Contraction Speed** | Slow, prolonged | Fast | Very fast, short duration |
| **Typical Location** | Postural muscles, back | Limbs | Extraocular muscles, digits |

*Mnemonic for Type 1 Fibers:* **"1 Slow Red Ox"** (Type **1**, **Slow** twitch, **Red** color, **Ox**idative metabolism).

### Innervation and Sensory Organs
*   **[[Motor Unit]]:** Consists of a single anterior horn neuron (alpha motor neuron) and all the corresponding muscle fibers it innervates.
*   **Motor End Plate:** The specialized neuromuscular junction between the terminal end of a motor axon and the skeletal muscle fiber.
*   **[[Muscle Spindle]]:** A spindle-shaped sensory stretch receptor located within the muscle belly. It measures 5–10 mm in length and is composed of a connective tissue capsule enclosing specialized [[intrafusal muscle fibers]]. It is innervated by [[gamma motor neurons]] and monitors changes in muscle length.

### Applied Anatomy & Clinical Correlation
*   **[[Duchenne Muscular Dystrophy]]:** An X-linked recessive disorder characterized by a defective dystrophin gene. Dystrophin normally anchors the contractile assembly of the myofibril to the sarcolemma; its absence leads to progressive muscle weakness and fiber damage.
*   **[[Polymyositis]]:** An autoimmune inflammatory disease of the muscle leading to marked inflammation and destruction of muscle fibers.
*   **Heat Rigor:** Exposure of skeletal muscle to temperatures above 43°C causes denaturation of muscle proteins, leaving the muscle in a permanent, irreversibly contracted state.
*   **Hypertrophy:** Skeletal muscles cannot undergo hyperplasia (cell division). Increase in muscle mass in response to exercise is strictly due to **hypertrophy** (an increase in the size of individual muscle fibers through the synthesis of more myofibrils).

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
