---
status: pending
tags: []
subject: Physiology
topic: Functional Anatomy And Functions Of The Ear
up: 1459
---

# Cochlear Hair Cells

### Functional Anatomy of Cochlear Hair Cells

Cochlear hair cells are the highly specialized auditory receptors responsible for the transduction of sound waves into electrical nerve impulses. They are situated within the [[organ of Corti]], which rests on the basilar membrane and extends from the apex to the base of the [[cochlea]].

The hair cells project their apical processes through the tough, membrane-like reticular lamina, which is structurally supported by the pillar cells (also known as rods of Corti). 

> [!warning] Diagram Alert
> cross-section of the organ of Corti showing the basilar membrane, Reissner's membrane, tectorial membrane, inner and outer hair cells, and supporting pillar cells

#### Classification of Cochlear Hair Cells
The cochlear hair cells are anatomically and functionally divided into two distinct groups based on their relationship to the tunnel formed by the rods of Corti:

| Feature | Inner Hair Cells | Outer Hair Cells |
| :--- | :--- | :--- |
| **Location** | Medial to the tunnel of Corti | Lateral to the tunnel of Corti |
| **Rows** | 1 single row | 3 parallel rows |
| **Quantity** | Approximately 3,500 | Approximately 20,000 |
| **Stereocilia Arrangement** | ~50 stereocilia arranged in 3 parallel linear rows | ~100 stereocilia arranged in a distinct W-shaped formation |
| **Relationship to Tectorial Membrane** | Do NOT directly touch or embed in the membrane | Tips of the longest stereocilia are firmly embedded in the tectorial membrane |
| **Size Variation** | Size remains constant along the basilar membrane | Size gradually increases from the base to the apex of the cochlea |
| **Primary Role** | Main sensory receptors for auditory signal transmission | Act as cochlear amplifiers; stimulated significantly only at high intensities to signal loud sounds |

*Mnemonic for Outer Hair Cell features:* **OUTER** 
**O**utside the tunnel of Corti
**U**p to 20,000 in number
**T**hree rows
**E**mbedded in the tectorial membrane
**R**espond to loud sounds / W-shaped **R**ows

### Ultrastructure of the Hair Cell Apical Surface
*   **Stereocilia:** Projecting upward from the apical surface of the hair cells are minute rod-shaped processes called stereocilia. They contain rigid cores of actin filaments coated with isoforms of [[myosin]].
*   **Height Gradient:** The stereocilia are arranged in an orderly height gradient, increasing progressively in height toward one side of the bundle.
*   **Tip-links:** The tips of adjacent stereocilia are physically tethered to one another by minute elastic strands known as tip-links. This linkage ensures that the entire bundle of stereocilia moves as a single mechanical unit.
*   **Transduction Channels:** Mechanically sensitive cation channels are positioned directly at the junction where the tip-links attach to the stereocilia.

### Mechanism of Auditory Transduction

The conversion of mechanical sound vibrations into electrical signals by the cochlear hair cells is a highly rapid and finely tuned process:

1.  **Mechanical Deflection:** Sound waves cause the basilar membrane to vibrate, creating a shearing force between the organ of Corti and the overlying tectorial membrane. This force bends the stereocilia.
2.  **Depolarization (Excitation):** When the stereocilia bend *toward* the tallest stereocilia, the tip-links are stretched. This lever action mechanically pulls open the transduction channels. 
3.  **Ion Influx:** Because the surrounding endolymph has a highly positive potential (~+80 mV) and a high concentration of potassium ions, K+ rushes into the cell down its electrochemical gradient, leading to depolarization of the hair cell. [[Calcium|Calcium ions]] (Ca2+) also enter the open channels.
4.  **Nerve Excitation:** Depolarization triggers the release of neurotransmitters at the base of the hair cell, which excites the synapsing auditory nerve fibers.
5.  **Hyperpolarization (Inhibition):** Bending the stereocilia in the *opposite direction* (away from the tallest stereocilia) introduces slack in the tip-links, closing the transduction channels and leading to hyperpolarization of the cell.

#### Rapid Adaptation Mechanism
To accurately process high-frequency sound waves, the hair cells must adapt almost instantaneously:
*   **Spring Response:** The tip-links can alter their attachment point along the shaft of the stereocilium, resetting their mechanical leverage.
*   **Calcium Binding:** Influxing calcium ions can physically bind to the open transduction channels, forcing them to require a greater mechanical force to remain open, thus reducing the statistical probability of the channel staying open.

### Innervation of Cochlear Hair Cells
The innervation of the organ of Corti forms a complex neural network essential for both transmitting and modulating auditory information.

*   **Afferent Innervation:** Approximately 90-95% of the sensory neurons in the spiral ganglion supply the inner hair cells. The axons of these neurons form the auditory nerve (the cochlear division of the vestibulocochlear nerve or cranial nerve VIII) and project to the brainstem.
*   **Efferent Innervation:** Efferent motor fibers, known as olivocochlear axons, arise from the [[superior olivary complex]] in the brainstem. These fibers descend and form synapses primarily on the bases of the outer hair cells and on the afferent axons of the inner hair cells. This efferent feedback helps tune and protect the cochlea from loud noises.

### Cochlear Microphonics
[[Cochlear Hair Cells#Cochlear Microphonics|Cochlear microphonics]] is a distinct electrical response that can be recorded from the cochlea. 
*   **Origin:** It represents the summated intracellular receptor potentials of many active hair cells, originating primarily from the outer hair cells.
*   **Characteristics:** It is generated instantaneously as large currents flow across the apical surface of the hair cells. Because it directly mirrors the vibration pattern of the basilar membrane, it is an oscillatory event that perfectly matches the frequency of the incoming acoustic stimulus.

### Clinical & Applied Physiology: Hair Cell Degeneration

Loss or damage to cochlear hair cells results in [[sensorineural deafness]], as these cells cannot naturally regenerate in humans.

*   **Drug-Induced Ototoxicity:** Chronic treatment with certain medications, most notably aminoglycoside antibiotics (such as [[streptomycin]], [[kanamycin]], and [[gentamicin]]), can cause toxic degeneration of the hair cells. These drugs physically block the mechanosensitive channels in the stereocilia, which ultimately triggers hair cell death.
*   **[[Presbycusis]]:** This is the progressive, age-related, senile degeneration of the cochlear hair cells and associated neurons. It commonly begins with a loss of sensitivity to high-frequency sounds.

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
