---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 98
---

# Muscle Fatigue

### Definition and Characteristics
Muscle fatigue is defined as the gradual decrease in the tension developed by a [[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]] when it is repeatedly stimulated, even though the stimulation continues. 
*   **Key physiological changes** include a decline in the amplitude of contraction, a decrease in the shortening velocity, and a prolonged relaxation period.
*   It can be of early or late onset, and its progression can be either fast or slow depending on the physiological conditions.

### Pathophysiological Mechanisms and Causes
Crucially, Muscle fatigue during exercise is **not** due to a total depletion of [[Adenosine triphosphate]] (ATP). Instead, fatigue serves as a protective mechanism to lower the rate of ATP hydrolysis and prevent complete ATP depletion, which would otherwise result in irreversible cell injury, death, or rigor. 

The primary mechanisms underlying fatigue include:

*   **Accumulation of Metabolites:** The buildup of various metabolic byproducts is a primary driver of decreased tension.
    *   **Inorganic phosphate (Pi):** Elevated intracellular Pi reduces muscle tension through three major mechanisms: (1) inhibiting Calcium (Ca2+) release from the Sarcoplasmic reticulum (SR), (2) decreasing the sensitivity of the contractile machinery to Calcium (Ca2+), and (3) directly altering Actin-myosin binding.
    *   **[[Metabolic Acidosis|Lactic acid]] and Hydrogen ions (H+):** Accumulation of these metabolites lowers intracellular pH (acidosis), which interferes with contractile protein function.
    *   **Potassium (K+):** Extracellular elevation of K+ around the Muscle fibers alters the membrane potential and reduces cellular excitability.
    *   **Oxygen free radicals:** Generated during strenuous exercise, these contribute to cellular fatigue and contractile dysfunction.
*   **Depletion of Nutrients and Substrates:**
    *   **Muscle glycogen:** Fatigue increases in almost direct proportion to the rate of depletion of Muscle glycogen stores. This depletion often occurs in highly specific, localized cellular compartments.
    *   **Oxygen:** Interruption of Blood flow through a contracting muscle leads to almost complete Muscle fatigue within 1 or 2 minutes due to the rapid loss of Oxygen and nutrient supply.
*   **Neuromuscular junction fatigue:** After intense and prolonged muscle activity, the transmission of the nerve signal through the Neuromuscular junction can diminish due to a decreased rate of release of [[Acetylcholine]] from presynaptic vesicles.
*   **Central Fatigue:** The [[Central nervous system]] (CNS) also contributes to fatigue, largely influencing how fatigue is perceived and tolerated by the individual during physical exertion.

### Factors Affecting Muscle Fatigue
The onset and severity of Muscle fatigue depend heavily on several physiological factors:
1.  **Type of Muscle fibers:** The proportion of fast-twitch versus slow-twitch fibers in the contracting muscle heavily dictates its fatigability.
2.  **Intensity and Duration:** Higher intensity and longer duration of exercise deplete reserves and build up toxic metabolites much faster.
3.  **Nutrient Availability:** Adequate delivery of Oxygen and [[Glucose]] significantly delays the onset of fatigue.
4.  **Vascular Perfusion:** Any condition leading to Ischemia or impaired Blood flow rapidly accelerates fatigue.

### Fiber Types and Fatigability
The composition of the Skeletal muscle dictates how quickly it will fatigue under stress. 

| Feature | Slow-Twitch Fibers (Type I) | Fast-Twitch Fibers (Type II) |
| :--- | :--- | :--- |
| **Fatigue Resistance** | High (Fatigue occurs slowly) | Low (Fatigue occurs quickly) |
| **Metabolism** | Oxidative / Aerobic | Glycolytic / Anaerobic |
| **Blood Supply** | Extensive capillary network | Less extensive blood vessels |
| **Mitochondria & Myoglobin** | High (Red muscle) | Low (White/Pale muscle) |
| **Typical Function** | Posture maintenance, endurance activities | Rapid movements, burst power, skilled movements |

> [!warning] Diagram Alert
> Flowchart showing the progression from repeated skeletal muscle stimulation to the depletion of glycogen/oxygen and accumulation of metabolites (Pi, Lactic acid, K+), ultimately leading to decreased calcium sensitivity, SR calcium release inhibition, and decreased muscle tension (Muscle Fatigue)

### Mnemonic
To easily remember the key causes and mechanisms of Muscle Fatigue, use the mnemonic **FATIGUES**:
*   **F**iber type (Fast-twitch fibers fatigue faster)
*   **A**TP protection (Fatigue prevents total ATP depletion)
*   **T**ransmission failure (Synaptic fatigue at the Neuromuscular junction)
*   **I**norganic phosphate (Pi) accumulation (Impairs Calcium (Ca2+) mechanics)
*   **G**lycogen depletion 
*   **U**navailability of Oxygen (Ischemia or decreased blood flow)
*   **E**xcess metabolites (Lactic acid, Hydrogen ions (H+), Potassium (K+))
*   **S**ystemic/Central fatigue (Central nervous system perception)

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
