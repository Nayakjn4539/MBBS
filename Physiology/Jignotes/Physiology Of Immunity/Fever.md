---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 494
---

# Fever

### Fever (Pyrexia) Overview

Fever, also known as pyrexia, is a defensive physiological response characterized by an elevation of the body temperature above the normal range. It is a hallmark of disease and plays a crucial role in the body's [[innate immunity]] by creating a hostile internal environment for invading microorganisms. 

When fever occurs, the thermoregulatory mechanisms behave as if the thermostat set point in the Adrenal Gland has been reset to a higher level.

### Etiology of Fever

The triggers for fever can be broadly classified into two categories:
1. **Infectious Conditions:** Caused by invading pathogens such as bacteria, viruses, fungi, and protozoa. 
2. **Non-infectious Conditions:** Arise from sterile tissue injury and [[inflammation]]. Examples include trauma, [[Myocardial Infarction)|myocardial infarction]], and inflammatory diseases like[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]]. Cases where the cause remains unidentified are designated as pyrexia of unknown origin (PUO).

### Pathogenesis of Fever

The mechanism of fever involves a complex interaction between the immune system and the [[central nervous system]].

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of fever from exogenous pyrogens to the resetting of the hypothalamic thermostat and the resulting physiological responses

1. **Introduction of Exogenous Pyrogens:** [[Streptococcus pyogenes#Toxins|Toxins]] from bacteria, such as lipopolysaccharide ([[Septic Shock|endotoxin]]) from gram-negative bacteria, enter the body. These are known as exogenous pyrogens.
2. **Activation of Immune Cells:** These toxins stimulate phagocytic cells including [[monocytes]], [[tissue macrophages]], and [[Kupffer cells]] in the liver.
3. **Release of Endogenous Pyrogens:** The activated immune cells produce and release a variety of [[Cytokines|cytokines]] into the circulation. The primary fever-inducing cytokines, known as endogenous pyrogens (EPs), include:
   * Interleukin-1Î² (IL-1Î²)
   * Interleukin-6 (IL-6)
   * Tumor necrosis factor-Î± (TNF-Î±)
   * Interferon-Î² (IFN-Î²) and Interferon-Î³ (IFN-Î³)
4. **Action on the Brain:** Because these circulating cytokines are large polypeptides, they cannot easily cross the Blood-Brain Barrier. Instead, they act on the organum vasculosum of lamina terminalis (OVLT), a circumventricular organ that lacks a tight blood-brain barrier.
5. **Prostaglandin Synthesis:** Activation of the OVLT stimulates the preoptic area of the hypothalamus to increase the local production of [[prostaglandins]], most notably Prostaglandin E2 (PGE2).
6. **Resetting the Thermostat:** PGE2 binds to EP3 receptors on the neurons of the hypothalamus. This binding raises the thermostat set point of the central thermoregulatory controller.
7. **Heat Generation and Conservation:** To reach the new, higher set point, the body initiates mechanisms to increase heat:
   * **Increased Heat Production:** Via shivering and brown adipose tissue thermogenesis.
   * **Decreased Heat Loss:** Via [[cutaneous vasoconstriction]] (which makes the skin feel cold).

**Mnemonic for Endogenous Pyrogens:**
To remember the main cytokines that cause fever, use the mnemonic **"I Feel 1 6 Temperatures Now"**:
* **I** = IFN (Interferons)
* **1** = IL-1 
* **6** = IL-6
* **T** = TNF-Î±

### Clinical Phases of a Febrile Episode

* **The Chill Phase:** When the hypothalamic set point is suddenly raised (e.g., to 103Â°F), the actual body temperature is temporarily lower than the new target. The person experiences chills, feels extremely cold, and exhibits shivering and cutaneous vasoconstriction until the new temperature is reached.
* **The Plateau Phase:** The body temperature reaches the new, higher set point and is maintained there. The chills stop, and the person feels neither hot nor cold.
* **The Crisis (Flush) Phase:** When the infection is cleared or antipyretics (e.g., [[aspirin]]) are administered, the set point is suddenly reduced back to normal. The current body temperature is now too high. The body responds with intense [[Sweating Mechanism|sweating]] and [[cutaneous vasodilation]] to rapidly dissipate heat.

### Physiological Benefits vs. Harmful Effects of Fever

While fever is often treated symptomatically, it is a highly conserved evolutionary response with distinct advantages, provided it does not reach extreme levels. 

| **Physiological Benefits** | **Harmful Effects (Hyperpyrexia)** |
| :--- | :--- |
| **Bacteriostatic Effect:** Inhibits the optimal growth temperature of many microorganisms (e.g., kills malarial parasites). | **Brain Damage:** Rectal temperatures over 41Â°C (106Â°F) for prolonged periods can cause permanent brain damage. |
| **Increased Enzymatic Activity:** Enhances body enzymes that inhibit pathogen growth. | **Heat Stroke and Death:** Temperatures exceeding 43Â°C can lead to fatal [[Fever 1#Heat Stroke\|heat stroke]] due to severe central nervous system depression. |
| **Enhanced Immune Function:** Increases antibody production and facilitates the action of [[interferons]]. | **Metabolic Derangements:** Produces negative nitrogen balance and [[alkalosis]]. |
| **Tumor Suppression:** [[Hyperthermia]] can slow the growth of some tumors. | **Loss of Consciousness:** High pyrexia suppresses brain centers leading to [[coma]]. |

*Note: Because of its immune benefits, mild to moderate fever should not be immediately brought down by antipyretics unless it poses a specific risk to the patient.*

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
