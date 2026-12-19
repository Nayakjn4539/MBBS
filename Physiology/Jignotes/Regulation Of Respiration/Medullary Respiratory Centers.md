---
status: pending
tags: []
subject: Physiology
topic: Regulation Of Respiration
up: 557
---

# Medullary Respiratory Centers

The respiratory center is a collection of neuronal groups located bilaterally in the medulla oblongata and pons of the brainstem. It is responsible for generating and regulating the rhythmic pattern of breathing. The medullary component, which is the primary site of automatic respiratory control, consists of three main groups of neurons: the pre-BÃ¶tzinger complex, the [[dorsal respiratory group]] (DRG), and the [[ventral respiratory group]] (VRG).

> [!warning] Diagram Alert
> Anatomical location and structural organization of the medullary respiratory centers including the DRG, VRG, and pre-BÃ¶tzinger complex within the brainstem

#### 1. Pre-BÃ¶tzinger Complex (pre-BÃ–TC)
The pre-BÃ¶tzinger complex acts as the primary pacemaker for respiration, similar to how the SA node functions in the heart.
*   **Location:** Situated bilaterally in the medulla, between the nucleus ambiguus and the lateral reticular nucleus.
*   **Function:** Contains synaptically coupled pacemaker cells that spontaneously generate the basic rhythmic pattern of breathing. This area serves as the central pattern generator (CPG) of respiration.
*   **Output:** These neurons discharge rhythmically and activate phrenic motor neurons in the spinal cord, which drive the contraction of the diaphragm to initiate inspiration.

#### 2. Dorsal Respiratory Group (DRG)
The DRG plays a fundamental role in controlling **inspiration** and establishing the basic respiratory rhythm.
*   **Location:** Extends along most of the length of the dorsal medulla, with the majority of its neurons concentrated in the nucleus tractus solitarius (NTS).
*   **Sensory Input:** The NTS is the primary sensory termination site for the vagus nerve (CN X) and [[glossopharyngeal nerve]] (CN IX). It receives and processes afferent signals from:
    *   [[Peripheral chemoreceptors]] (aortic and carotid bodies)
    *   Arterial baroreceptors
    *   Stretch receptors and other sensory receptors in the [[Anantomical development of lungs|lungs]] and airways.
*   **Motor Output & The Inspiratory Ramp Signal:** 
    *   During quiet breathing, the DRG sends a gradually increasing signalâ€”the **inspiratory ramp signal**â€”to the inspiratory muscles (mainly the diaphragm via the phrenic nerve).
    *   The signal begins weakly and steadily increases in a "ramp" manner for about 2 seconds, then abruptly ceases for about 3 seconds, allowing for passive expiration due to the elastic recoil of the lungs and chest wall.
    *   **Advantage:** This ramp mechanism ensures a smooth, steady expansion of the lungs rather than abrupt, gasping breaths.

#### 3. Ventral Respiratory Group (VRG)
The VRG contains both inspiratory and expiratory neurons and is primarily active during **forceful breathing**.
*   **Location:** Located in the ventrolateral medulla, about 5 mm anterior and lateral to the DRG. It spans from the nucleus retrofacialis and nucleus ambiguus rostrally to the nucleus retroambiguus caudally.
*   **Functions:**
    *   Unlike the DRG, the VRG is almost completely **inactive during normal, quiet respiration**.
    *   It does not participate in the basic rhythmic pacing of breathing.
    *   It is activated when high levels of pulmonary ventilation are required (e.g., during intense exercise).
    *   Provides powerful expiratory signals to the abdominal muscles during **forceful expiration** and also contributes to forceful inspiration.
*   **Subdivisions:**
    *   **Rostral Expiratory Region (BÃ¶tzinger complex):** Drives the expiratory activity of the caudal region.
    *   **Middle Inspiratory Region:** Controls inspiration and regulates the caliber of the [[upper respiratory tract]] by projecting to motor neurons that innervate muscles of the [[pharynx]] and [[larynx]].
    *   **Caudal Expiratory Region:** Projects to spinal motor neurons that innervate accessory [[muscles of expiration]].

> **Mnemonic:** **DIVE** ðŸ¤¿
> **D**orsal respiratory group primarily controls **I**nspiration.
> **V**entral respiratory group primarily controls forceful **E**xpiration (though it handles both during strenuous activity).

#### 4. [[Central Chemoreceptors]]
While not directly generating the breathing rhythm, the medullary centers are heavily influenced by local chemical changes.
*   **Location:** Located bilaterally just beneath the ventral surface of the medulla.
*   **Function:** Highly sensitive to changes in hydrogen ion (H+) concentration in the [[cerebrospinal fluid]] (CSF) and brain interstitial fluid. 
*   **Mechanism:** [[Carbon Dioxide Transport in Blood|Carbon dioxide]] (CO2) from arterial blood easily crosses the [[Blood-Brain Barrier\|blood-brain barrier]]. Once inside the CSF, it combines with water (catalyzed by carbonic anhydrase) to form carbonic acid, which dissociates into H+ and bicarbonate. The resulting H+ directly stimulates the chemosensitive area, which in turn powerfully excites the respiratory centers to increase [[alveolar ventilation]].

### Summary Comparison of Major Medullary Groups

| Feature | Dorsal Respiratory Group (DRG) | Ventral Respiratory Group (VRG) |
| :--- | :--- | :--- |
| **Primary Location** | Nucleus tractus solitarius (NTS) | Nucleus ambiguus & Nucleus retroambiguus |
| **Main Function** | Inspiration and basic respiratory rhythm | Forceful expiration and forceful inspiration |
| **Activity during Quiet Breathing** | Active (generates inspiratory ramp) | Inactive |
| **Activity during Heavy Breathing** | Active | Highly Active |
| **Major Sensory Inputs** | Vagus nerve & Glossopharyngeal nerve | Receives "spillover" signals from DRG |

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
