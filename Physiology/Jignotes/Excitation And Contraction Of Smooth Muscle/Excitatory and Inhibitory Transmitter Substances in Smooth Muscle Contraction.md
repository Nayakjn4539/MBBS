---
status: pending
tags: []
subject: Physiology
topic: Excitation And Contraction Of Smooth Muscle
up: 128
---

# Excitatory and Inhibitory Transmitter Substances in Smooth Muscle Contraction

### Innervation of Smooth Muscle
* Unlike skeletal muscle, smooth muscle does not possess highly structured neuromuscular junctions.
* Autonomic nerve fibers branch diffusely on top of a sheet of muscle fibers, forming **diffuse junctions**.
* Instead of releasing transmitters directly into a specialized cleft, the neurotransmitter is secreted into the matrix coating of the smooth muscle, diffusing a short distance to the cells.
* The fine terminal axons feature multiple bulbous enlargements known as varicosities.
* [[Leprosy|Schwann cells]] covering the axons are interrupted at these varicosities, allowing the synaptic vesicles within them to release their neurotransmitters into the extracellular space.

### Major Transmitter Substances
The two primary neurotransmitters secreted by autonomic nerves that innervate smooth muscle are:
1. **[[Acetylcholine]] (ACh)** (typically from parasympathetic fibers)
2. **[[Norepinephrine]] (NE)** (typically from sympathetic fibers)

* Importantly, these two transmitters are never secreted by the same nerve fibers. 
* Certain synaptic vesicles in autonomic endings may also contain co-transmitters or non-adrenergic non-cholinergic (NANC) substances.

### Mechanisms of Excitation and Inhibition
A defining feature of smooth muscle is that a single neurotransmitter can act as an excitatory agent in one organ and an inhibitory agent in another. 

* **The Rule of Antagonism:** In general, if Acetylcholine excites a specific smooth muscle fiber, Norepinephrine will inhibit it. Conversely, if Acetylcholine inhibits a fiber, Norepinephrine will usually excite it.
* **Role of Receptor Proteins:** The actual response (excitation or inhibition) is not determined by the chemical nature of the neurotransmitter itself, but by the specific **receptor proteins** located on the [[cell membrane]] of the smooth muscle cell.
* Binding to an **excitatory receptor** causes cell depolarization and contraction (often via opening [[Methods of Transport Across cell Membrane|calcium channels]] or [[Ion channels and pores\|sodium channels]]), whereas binding to an **inhibitory receptor** causes hyperpolarization and relaxation (often via closing calcium channels or opening potassium channels).

### Tissue-Specific Examples of Transmitter Actions

| Target Organ / Tissue | Neurotransmitter | Primary Receptor | Physiological Action |
| :--- | :--- | :--- | :--- |
| **Vascular Smooth Muscle** | Norepinephrine | Alpha-1 adrenergic receptors | **Excitation** (Vasoconstriction) |
| **Skeletal Muscle Blood Vessels** | [[Epinephrine]] / Norepinephrine | Beta-2 adrenergic receptors | **Inhibition** (Vasodilation) |
| **Intestinal Smooth Muscle** | Acetylcholine | [[Muscarinic receptors]] | **Excitation** (Increased motility/contraction) |
| **Intestinal Smooth Muscle** | Norepinephrine | Adrenergic receptors | **Inhibition** (Decreased motility/relaxation) |
| **Bronchial Smooth Muscle** | Epinephrine | Beta-2 adrenergic receptors | **Inhibition** (Bronchodilation) |
| **Sphincters (e.g., GI tract)** | Norepinephrine | Alpha-1 adrenergic receptors | **Excitation** (Contraction) |

### Non-Adrenergic, Non-Cholinergic (NANC) Transmitters
Aside from the classic autonomic transmitters, other chemical mediators can excite or inhibit smooth muscle:
* **[[Nitric Oxide]] (NO):** A powerful gaseous transmitter that activates guanylyl cyclase, increasing intracellular cGMP to cause profound smooth muscle relaxation (e.g., vasodilation and sphincter relaxation).
* **Vasoactive Intestinal Polypeptide (VIP):** Acts as an inhibitory neurotransmitter in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], causing smooth muscle relaxation.
* **[[Adenosine Triphosphate]] (ATP):** Can be co-released with NE from sympathetic nerves to cause rapid contraction of vascular smooth muscle.

> [!warning] Diagram Alert
> Flowchart showing autonomic nerve varicosities releasing acetylcholine or norepinephrine onto smooth muscle cells featuring both excitatory and inhibitory receptor pathways

### Mnemonic
To easily remember the reciprocal actions of the major transmitters on the gut versus the blood vessels:
**"Fight or Flight (NE)"** *halts the gut* (inhibition/relaxation) but *pumps the blood* (excitation/vasoconstriction).
**"Rest and Digest (ACh)"** *juices the gut* (excitation/contraction).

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
