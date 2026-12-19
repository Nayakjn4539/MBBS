---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 173
---

# Piroxicam

### Classification and Overview
Piroxicam is a long-acting, potent nonsteroidal anti-inflammatory drug (NSAID) belonging to the chemical class of [[enolic acid derivatives]], commonly referred to as oxicams. It possesses strong anti-inflammatory, analgesic, and antipyretic properties, with an overall anti-inflammatory potency that is comparable to [[indomethacin]].

### Mechanism of Action
Piroxicam modulates [[inflammation]] through multiple, diverse cellular mechanisms:
* **Enzyme Inhibition**: Acts as a nonselective, reversible inhibitor of the cyclooxygenase ([[Cyclooxygenase Inhibitors|COX]]) enzyme.
* **Synovial Fluid Effects**: Significantly lowers prostaglandin concentration in the synovial fluid of joints.
* **Platelet Function**: Inhibits [[Platelets|platelet aggregation]], which consequently prolongs the bleeding time.
* **Immune Modulation**: Decreases the production of free radicals and the IgM rheumatoid factor.
* **Cellular Migration**: Exerts a strong inhibitory effect on leucocyte chemotaxis to the sites of tissue injury and inflammation.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of piroxicam including cox enzyme inhibition and reduction of leucocyte chemotaxis

### Pharmacokinetics
| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Absorption** | Rapid and complete following oral administration. |
| **Protein Binding** | Highly bound to [[plasma proteins]] (approximately 99%). |
| **Metabolism** | Largely metabolized in the liver via hydroxylation and glucuronide conjugation. |
| **Excretion** | Excreted via urine and [[bile]]. |
| **Enterohepatic Cycling** | Present, contributing significantly to its prolonged duration of action. |
| **Half-life (tÂ½)** | Very long, lasting nearly 2 days, which allows for single daily administration. |
| **Steady State** | Target steady-state plasma concentration is achieved in about a week of continuous dosing. |

### Clinical Uses
Due to its slow onset of action and relatively higher toxicity profile, piroxicam is generally not considered a first-choice drug for any condition, but it is highly suitable for long-term management of chronic inflammatory diseases. 
*[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]]
* [[Osteoarthritis]]
* [[Ankylosing spondylitis]]
* Acute gout
* Musculoskeletal injuries
* Pain management in dentistry

### Dosage
* **Initial Dose**: 20 mg twice daily (BD) for the first two days.
* **Maintenance Dose**: 20 mg once daily (OD).

### Adverse Effects
Piroxicam is known to have a narrow therapeutic range.
* **Gastrointestinal**: Gastrointestinal side effects are more frequent than with [[ibuprofen]]. While low doses are generally better tolerated and less ulcerogenic than indomethacin, higher doses frequently precipitate [[Peptic Ulcer Disease|peptic ulcer]] formation and [[Upper GI bleeding|gastrointestinal bleeding]].
* **Dermatological**: Skin rashes and pruritus occur in about 1% of patients. There is a recognized risk of serious skin reactions.
* **Renal**: Can cause fluid retention leading to [[edema]] and reversible azotaemia.

### Mnemonic for Piroxicam
To easily remember the pharmacological profile of **PIROXICAM**:
* **P**rolonged half-life (nearly 2 days)
* **I**gM rheumatoid factor production decreased
* **R**heumatoid arthritis & osteoarthritis indication
* **O**xicam derivative (enolic acid class)
* **X**-tra GI side effects (frequent ulcers/bleeding at high doses)
* **I**nhibits COX enzyme and leukocyte chemotaxis
* **C**ycling (undergoes enterohepatic cycling)
* **A**cute gout
* **M**etabolized in the liver (hydroxylation & conjugation)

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
