---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 942
---
# Cloxacillin

**Drug Class:** Beta-Lactam Antibiotics > [[Penicillins]] > Penicillinase-Resistant Penicillins (Isoxazolyl Penicillins)

#### Mechanism of Action
*   Like other members of the beta-lactam antibiotics class, cloxacillin exerts a bactericidal effect by binding to and inhibiting penicillin-binding proteins (PBPs), which are essential for bacterial cell wall synthesis and the cross-linking of peptidoglycan.
*   **Unique structural feature:** It possesses an isoxazolyl side chain that provides steric hindrance, preventing the drug's degradation by beta-lactamase enzymes (specifically penicillinase) produced by staphylococci.

> [!warning] Diagram Alert
> diagram illustrating the chemical structure of cloxacillin, highlighting the bulky isoxazolyl side chain that physically blocks the beta-lactamase enzyme from hydrolyzing the beta-lactam ring

#### Antimicrobial Spectrum
*   **Strong Activity:** Highly effective against penicillinase-producing staphylococci, providing targeted coverage for organisms like [[Staphylococcus aureus]].
*   **Lack of Activity:** It is definitively **NOT** active against Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]).
*   **Weaker Activity:** It has weaker activity against [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]]-sensitive organisms compared to classical penicillins, and thus should not be used as a substitute for Penicillin G in infections where standard penicillins are indicated.

#### Pharmacokinetics (ADME)
| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Exhibits rapid but incomplete oral absorption (30%-80%). The drug is highly **acid-resistant**. **Food interference:** Absorption is significantly decreased by food, so oral doses must be taken dependably on an empty stomach (1 hour before or 2 hours after meals). |
| **Distribution** | It is highly bound to [[plasma proteins]] (>90%). It distributes widely into tissues and can penetrate the [[cerebrospinal fluid]] (CSF) in concentrations adequate to treat staphylococcal meningitis. |
| **Metabolism** | The drug is partially degraded by the liver. |
| **Excretion** | Primarily excreted via the kidneys (tubular secretion) along with some biliary elimination. It has a very short plasma half-life of approximately 30 to 60 minutes. |
| **Special Populations** | **No dosing adjustments** are needed for patients with [[Acute renal failure\|renal failure]]. Furthermore, cloxacillin is not removed from the circulation to a significant degree by hemodialysis. |

#### Clinical Indications
*   **Staphylococcal Infections:** Primarily indicated for treating local and systemic infections caused by susceptible penicillinase-producing staphylococci.
*   **Severe Systemic Infections:** Intramuscular or intravenous administration is utilized for severe conditions, including staphylococcal meningitis and bacteremia.
*   **Gastrointestinal Tract:** Used as a targeted treatment for staphylococcal enteritis caused by resistant Staphylococcus strains.
*   **Combination Therapy:** Frequently combined with [[amoxicillin]] (e.g., Amoxicillin + cloxacillin) to provide a broader empirical coverage against both gram-positive and gram-negative pathogens, covering specifically for staphylococcal involvement.

#### Dosage & Administration
*   **Oral Route:** 0.25-0.5 g every 6 hours. *Crucial patient instruction:* Must be administered on an empty stomach for dependable absorption.
*   **Parenteral Route (IM/IV):** 0.25-1.0 g every 6 hours is injected to achieve the higher blood levels necessary for resolving severe infections.

#### Adverse Effects
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** Can cause classic allergic responses ranging from a maculopapular rash to life-threatening [[anaphylaxis]], due to cross-reactivity with all penicillins.
*   **Gastrointestinal Disturbances:** Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]] can occur, especially utilizing oral forms. 
*   **Local Irritation:** Injection site pain when administered via intramuscular injection, or [[thrombophlebitis]] via the intravenous route. 

#### ðŸ’¡ Memory Aid: The "C-L-O-X" properties of Cloxacillin
*   **C**overs staph (exceptional targeting for penicillinase-producing Staphylococcus).
*   **L**acks efficacy against MRSA.
*   **O**ral absorption requires an empty stomach.
*   e**X**creted by kidneys (but requires **NO** renal dose adjustment).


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
