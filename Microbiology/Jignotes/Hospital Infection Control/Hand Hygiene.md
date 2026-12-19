---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 416
---

# Hand Hygiene

### Hand Hygiene in Hospital Infection Control

Hand hygiene is the single most important and effective measure to prevent the transmission of healthcare-associated infections (HAIs) and harmful microbes. It is a core component of [[standard precautions]] used to protect both the healthcare workers and the patients from cross-infection. 

#### Modalities of Hand Hygiene
There are two primary methods of performing hand hygiene, each indicated for specific clinical situations. 

| Feature | Hand Rub (Alcohol-based) | Hand Wash (Soap and Water) |
| :--- | :--- | :--- |
| **Composition** | 70–80% ethyl alcohol and 2–4% chlorhexidine | Antimicrobial soaps (liquid/gel/bar) or ordinary soap |
| **Duration** | **20–30 seconds** | **40–60 seconds** |
| **Advantages** | Faster, more effective at reducing bacterial load, less drying to the skin, no need for a sink/water. | Physically removes dirt, organic matter, and pathogen spores (e.g., *[[Clostridium difficile]]*). |
| **Indications** | Routine ward rounds, intensive care units, between standard patient contacts. | Mandatory when hands are **visibly soiled** with blood, pus, or excreta. |
| **Additional Uses** | When moving from a contaminated body site to a clean body site on the same patient. | After using the toilet, before/after eating, and handling patients with diarrhea/incontinence. |

#### WHO's Five Moments for Hand Hygiene
The [[World Health Organization#World Health Organization|World Health Organization]] (WHO) has defined specific clinical opportunities where hand hygiene is strictly indicated to interrupt the transmission of microorganisms.

1. **Before touching a patient:** Prevents the transfer of hospital flora from the healthcare worker to the patient.
2. **Before any clean/aseptic procedure:** Prevents the introduction of pathogens into the patient's body (e.g., before inserting an intravenous catheter or urinary catheter).
3. **After any body fluid exposure risk:** Protects the healthcare worker and the healthcare environment from harmful patient pathogens (e.g., after drawing blood or handling waste).
4. **After touching a patient:** Protects the healthcare worker and environment from the patient's colonizing flora.
5. **After touching a patient's surroundings:** Protects the healthcare worker against microbes surviving on inanimate objects (e.g., bed rails, monitors).

> [!warning] Diagram Alert
> WHO's 5 moments of hand hygiene showing a patient in a hospital bed and the 5 specific zones/moments for hand washing opportunities

#### Steps of Hand Rubbing and Hand Washing
To ensure all surfaces of the hands are adequately decontaminated, the WHO recommends a standard sequence of steps. Whether using a hand rub or a hand wash, the friction steps remain the same (after dispensing the product). 

**Mnemonic to remember the sequence of steps:** 
**P**enguins **B**ring **I**ce, **K**oalas **T**hrow **T**iny **W**alruses.
*   **P**alms
*   **B**acks
*   **I**nterlaced
*   **K**nuckles (Interlocked)
*   **T**humbs
*   **T**ips
*   **W**rists

**Detailed Steps:**
1. **Palms:** Rub hands palm to palm.
2. **Backs:** Rub the back of each hand with the palm of the other hand, with fingers interlaced.
3. **Interlaced:** Rub palm to palm with fingers interlaced (to clean the web spaces).
4. **Knuckles (Interlocked):** Rub the backs of the fingers to the opposing palms with fingers interlocked/clasped.
5. **Thumbs:** Rub each thumb in a rotational motion while clasped in the opposite palm.
6. **Tips:** Rub the tips of the fingers (nails) onto the opposite palm in a circular motion.
7. **Wrists:** Rub each wrist in a rotational motion.

*(Note: For hand washing, hands must be rinsed thoroughly with water afterward and dried completely using a sterile paper towel. The tap should be turned off using the elbow or the paper towel to prevent recontamination).*

> [!warning] Diagram Alert
> Sequential steps of hand rubbing and hand washing showing the specific hand movements for each of the 7 steps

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
