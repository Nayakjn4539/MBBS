---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 99
---

# Remodeling of Muscle

### General Principles of Muscle Remodeling
[[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]] is highly plastic and continually remodels to match the functional demands placed upon it. The remodeling process can alter muscle diameter, length, strength, [[Facial Nerve#Vascular Supply|vascular supply]], and even muscle fiber types to some degree. 
*   **Rapidity of Change:** Remodeling is relatively fast. In highly active muscles, contractile proteins can be entirely replaced in as little as 2 weeks.
*   **Physical Basis:** The body modifies muscle structure primarily by altering the balance between protein synthesis and protein degradation.

---

### Muscle Hypertrophy
Muscle hypertrophy refers to an increase in the total mass and size of a muscle. 
*   **Primary Mechanism:** Hypertrophy is almost entirely the result of an increase in the cross-sectional diameter of preexisting individual muscle fibers, rather than the creation of new fibers. 
*   **Structural Changes:** Resistance training increases the number of myofibrils and adds new sarcomeres in parallel. This doubles the maximal force of contraction but does not alter the maximal velocity of shortening.
*   **Hormonal Influence:** Inherited genetics and [[testosterone]] levels significantly dictate the baseline and maximal potential size of muscles (giving males generally larger muscle mass).
*   **Molecular Basis:**
    *   **Activation:** High-intensity resistance exercise triggers the Akt-mTOR signaling pathway. This promotes an increase in net protein synthesis.
    *   **Inhibition:** The same stimuli simultaneously inhibit the FoxO pathway (Forkhead box O protein–atrogene pathway), effectively downregulating protein degradation.

> [!warning] Diagram Alert
> Flowchart illustrating the cellular signals of muscle hypertrophy, showing mechanical stretch activating the Akt-mTOR pathway to increase protein synthesis, while suppressing the FoxO pathway to decrease protein degradation.

---

### Muscle Hyperplasia
Muscle hyperplasia is defined as an increase in the actual number of muscle fibers.
*   **Prevalence:** In humans, it is relatively rare and accounts for only a very small percentage (a few percent) of muscle enlargement.
*   **Condition for Occurrence:** It generally only occurs under conditions of extreme, sustained muscle force generation.
*   **Mechanism:** Occurs via the linear splitting of previously massively enlarged muscle fibers down the middle along their entire length, resulting in the formation of entirely new, independent fibers.

---

### Adjustments in Muscle Length
Muscles can physically lengthen or shorten in response to prolonged anatomic changes (such as skeletal bone growth or limb immobilization).
*   **Muscle Lengthening:** Accomplished by the formation and addition of new sarcomeres in series at the tendinous ends of the muscle cells (the myotendinous junction).
*   **Muscle Shortening:** If a muscle is chronically immobilized in a shortened position (e.g., due to a cast or improper fracture setting), the muscle fiber adapts by eliminating terminal sarcomeres.

---

### Muscle Atrophy
Muscle atrophy is a decrease in total muscle mass and strength due to either disuse or loss of innervation. 

#### Molecular Mechanisms of Atrophy
*   **Decreased Synthesis:** Inhibition of the PI3K/Akt signaling pathway.
*   **Increased Degradation:** Activation of the FoxO pathway. This upregulates the expression of proteases (such as caspase 3) and increases ubiquitination via ubiquitin ligases, which tag contractile proteins for destruction by the [[proteasome]].

> **Mnemonic:** **FOX**es eat away at your muscles! 
> (The **FoxO** pathway is the primary driver of protein degradation and muscle atrophy).

#### 1. Disuse Atrophy
*   Occurs when a muscle is inactive for extended periods (e.g., bed rest, limb in a cast, zero-gravity environments in space). 
*   It is reversible if regular [[Mechanism of Skeletal Muscle Contraction|muscle contraction]] and loading are resumed. Type I (slow-twitch fibers) are typically the most susceptible to disuse changes.

#### 2. Denervation Atrophy
*   Occurs when a muscle loses its nerve supply (damage to the alpha motor neuron). The muscle immediately loses the necessary trophic signals and contractile stimulation.
*   **Timeline of Degeneration:**
    *   *Immediately:* Atrophy begins. The muscle exhibits fasciculations (visible, jerky twitches from degenerating distal axons).
    *   *Within Days:* Progression to fibrillations (spontaneous, repetitive, microscopic contractions). The [[sarcolemma]] spreads nicotinic acetylcholine receptors over its entire surface, causing denervation hypersensitivity to circulating [[acetylcholine]].
    *   *~2 Months:* Marked degenerative changes in the muscle fibers become prominent.
    *   *1 to 2 Years:* Degenerating muscle fibers are irreversibly replaced by adipose tissue and fibrous connective tissue. 
*   **Complications:** The replacement fibrous tissue has a tendency to progressively contract and shorten, creating permanent, debilitating contractures.
*   **Reversibility:** Full functional return requires the nerve to regenerate and re-establish the neuromuscular junction within a few months. Beyond 1-2 years, functional recovery is impossible.

---

### Comparison of Skeletal Muscle Remodeling

| Feature | Muscle Hypertrophy | Muscle Hyperplasia | Muscle Atrophy |
| :--- | :--- | :--- | :--- |
| **Definition** | Increase in fiber diameter / size | Increase in fiber number | Decrease in fiber size / mass |
| **Primary Cause** | Resistance training, load-bearing | Extreme force generation (rare) | Disuse, denervation, immobilization |
| **Key Pathway** | Activation of Akt-mTOR signaling pathway | Linear fiber splitting | Activation of FoxO pathway |
| **Net Effect on Sarcomeres** | Increased sarcomeres in parallel | Independent new fibers formed | Loss of myofibrillar proteins |
| **Reversibility** | Reverses with disuse | Unknown | Reversible early; irreversible if denervated > 1-2 years |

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
