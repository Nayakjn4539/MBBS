---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 426
Date: 2026-09-16
Time: 15:05
video link:
---

# Surgical Site Infection

### Definition and Overview

Surgical site infections (SSI) are a major category of [[Hospital Infection Control|Hospital Acquired Infections]] (HAIs) defined as infections that develop at the surgical site within 30 days of the surgery. 

*   They account for approximately 15% of all [[nosocomial infections]].
*   **Under-reporting:** SSIs are frequently under-reported because a substantial proportion (up to 50%) of these infections manifest after the discharge of the patient from the hospital.

---

### Classification of Surgical Wounds and Microbial Etiology

The source of the pathogen usually dictates the type of microorganisms involved. Wounds are generally classified into different categories, and the expected bacterial flora changes based on whether the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] or other non-sterile sites were breached.

> [!warning] Diagram Alert
> flowchart showing the classification of surgical wounds and their respective common bacterial pathogens

#### 1. Clean Wounds
In these procedures, no contaminated tracts (like respiratory, alimentary, or genitourinary) are entered.
*   **Source of Infection:** The skin flora of the surgery team or environmental organisms.
*   **Most Common Agent:** [[Staphylococcus aureus]] is the single most common cause of surgical site wound infections.

#### 2. Clean-Contaminated, Contaminated, or Dirty Wounds
In these procedures, there is a planned or accidental breach into the bowel, respiratory, or urogenital tracts.
*   **Source of Infection:** The patient's endogenous flora.

| Wound Type | Common Bacterial Agents |
| :--- | :--- |
| **Most Clean Wounds** | • Staphylococcus aureus <br> • Coagulase-negative staphylococci (e.g., Staphylococcus epidermidis) <br> • Enterococcus species <br> • [[Candida albicans]] |
| **Compromised Bowel Integrity** | • **Gram-negative flora:** [[Escherichia coli]], [[Klebsiella]] <br> • **Anaerobic organisms:** Bacteroides, Prevotella |

> **Mnemonic:** For common agents in clean wounds, remember **S**urgeons **S**crub **E**very **C**ut!
> *   **S** - Staphylococcus aureus
> *   **S** - Staphylococcus epidermidis (CoNS)
> *   **E** - Enterococcus
> *   **C** - Candida albicans

---

### Risk Factors for Acquiring SSI

The pathogenesis of an SSI depends heavily on the virulence of the microorganism, the microbial load, and the opposing effectiveness of the host defense mechanisms.

#### Host / Patient Factors
*   Advanced age
*   [[Obesity]]
*   [[Integrated Child Development Services|Malnutrition]]
*   [[Diabetes mellitus]]
*   [[Immunosuppression]]
*   Pre-existing infections at a remote site that can spread to the wound via the bloodstream (hematogenous dissemination).

#### Operative / Procedural Factors
*   **Pre-operative Shaving:** The time interval between pre-operative shaving of the surgical site and the surgery significantly impacts infection risk. Shaving more than 12 hours prior to surgery increases the risk due to micro-abrasions acting as multiplication sites for skin flora.
*   **Antibiotic Timing:** Inappropriate timing of the prophylactic antimicrobial agent.

---

### Prevention and Prophylaxis

Strict adherence to infection control procedures is mandatory to minimize the incidence of SSIs.

1.  **Antimicrobial Prophylaxis:** 
    *   **Timing:** Antimicrobial prophylaxis must be administered **1 hour prior** to the incision, usually alongside the induction of anesthesia.
    *   **Goal:** To achieve adequate tissue concentrations of the antibiotic to prevent the seeding of organisms on the surgical site.
2.  **Pre-operative Preparation:** Hair removal should be avoided unless necessary. If required, clipping immediately before the surgery is preferred over shaving.
3.  **Strict Asepsis:** Proper [[Epilation Forceps#Sterilization|sterilization]] of [[Enucleation#Surgical Instruments|surgical instruments]] and maintenance of strict aseptic techniques in the operation theater.
4.  **Standard Precautions:** Rigorous [[hand hygiene]] (hand washing/surgical scrubbing) by the healthcare workers and proper use of personal protective equipment.

---

### Role in HAI Surveillance

SSIs are closely monitored by the [[Hospital Infection Control Committee]] (HICC). The HICC conducts ongoing [[HAI surveillance]] using four key parameters to assess hospital safety and infection rates:
1.  **SSI** (Surgical site infections)
2.  **CA-UTI** ([[Catheter associated urinary tract infection]])
3.  **CLABSI** (Central line associated bloodstream infection)
4.  **VAP** ([[Ventilator associated pneumonia]])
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
