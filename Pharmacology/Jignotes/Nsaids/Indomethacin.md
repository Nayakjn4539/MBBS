---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 172
---

# Indomethacin

Indomethacin is a highly potent, nonselective cyclooxygenase ([[Cyclooxygenase Inhibitors|COX]]) inhibitor belonging to the class of Nonsteroidal anti-inflammatory drugs (NSAIDs). It is specifically a methylated indole derivative (or indole acetic acid derivative) characterized by its prompt antipyretic action and powerful anti-inflammatory properties. Due to its high toxicity profile and the availability of safer alternatives, its routine clinical use is currently limited and mostly reserved for specific conditions or as a steroid-sparing agent.

#### **Mechanism of Action**
Indomethacin works via multiple pathways to reduce inflammation and pain:
*   **COX Inhibition:** It acts as a potent, nonselective inhibitor of cyclooxygenase enzymes, leading to a profound reduction in prostaglandin synthesis (PG synthesis).
*   **Leukocyte Inhibition:** It suppresses the motility of polymorphonuclear leukocytes ([[Leukocyte Classification#Neutrophils|neutrophils]]).
*   **Biosynthetic Depression:** It depresses the biosynthesis of [[mucopolysaccharides]].
*   **Vascular Effects:** It possesses a direct, COX-independent vasoconstrictor effect.
*   **Toxicity Mechanism:** In toxic doses, it acts similarly to aspirin by uncoupling [[Oxidative Phosphorylation|oxidative phosphorylation]].

> [!warning] Diagram Alert
> Mechanism of action of Indomethacin detailing nonselective COX inhibition, suppression of neutrophil motility, and uncoupling of oxidative phosphorylation at toxic doses

#### **Pharmacokinetics (ADME)**

| Pharmacokinetic Phase | Characteristics |
| :--- | :--- |
| **Absorption** | Exhibits excellent oral bioavailability with peak plasma concentrations achieved within 1 to 2 hours. Rectal absorption via suppository is slow but dependable. |
| **Distribution** | Highly bound to [[plasma proteins]] (approximately 90%). Achieves low concentrations in the [[cerebrospinal fluid]] ([[Organization Of Nervous System\|CSF]]), but synovial fluid concentration equals plasma within 5 hours of administration. |
| **Metabolism** | Undergoes partial metabolism in the liver to inactive products. The drug and its metabolites undergo significant enterohepatic cycling. |
| **Excretion** | Excreted primarily by the [[kidney]]. The plasma half-life is variable (due to enterohepatic cycling) but averages roughly 2.5 hours (range: 2-5 hours). |

#### **Clinical Indications & Therapeutic Uses**
Because it primarily relieves inflammatory or tissue injury-related pain (and is roughly 20 times more potent than [[aspirin]]), indomethacin is utilized for specific, severe conditions:
1.  **Rheumatological Disorders:** Used in moderate-to-severe[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]], [[osteoarthritis]], and [[ankylosing spondylitis]].
2.  **Gout:** Highly effective as a first-line agent or [[Drugs for Threadworm#Drug of Choice|drug of choice]] for acute gouty arthritis.
3.  **Neonatal Care:** An intravenous formulation is specifically approved to induce the closure of a persistent [[patent ductus arteriosus]] in premature infants. 
4.  **Musculoskeletal Pain:** Employed in the management of acute painful shoulder and other inflammatory musculoskeletal injuries.

#### **Adverse Effects**
Indomethacin has a very high incidence of adverse drug reactions, affecting 35% to 50% of patients who receive it.

*   **Central Nervous System (CNS):** A severe frontal headache is the most frequent CNS side effect. Other prominent CNS issues include dizziness, [[vertigo]], ataxia, light-headedness, and mental confusion. Severe psychiatric effects such as hallucinations, psychosis, severe depression, [[seizures]], and suicide have also been reported. 
*   **Gastrointestinal (GI):** High incidence of gastric irritation, nausea, anorexia, gastric bleeding, and [[Epidemiology & control of acute diarrheal disease|diarrhea]]. Can cause fatal ulcerative lesions of the bowel and [[acute pancreatitis]].
*   **Hematopoietic:** Leads to decreased platelet aggregability (increasing bleeding risk), [[neutropenia]], [[Drug Induced Thrombocytopenia|thrombocytopenia]], and rarely [[aplastic anemia]].
*   **Hepatic:** Rare but potentially fatal hepatitis can occur.
*   **Renal:** Renal toxicity is a major limitation, particularly when treating neonates for patent ductus arteriosus; therapy must be interrupted if urine output falls below 0.6 mL/kg/h.
*   **Other:** [[Leukopenia]], rashes, and various [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]].

> **Mnemonic for Indomethacin Adverse Effects & Uses:** 
> **"INDO"**
> **I** - **I**ntestinal distress (Ulcers, bleeding, diarrhea)
> **N** - **N**ephrotoxicity / **N**eutropenia
> **D** - **D**uctus arteriosus closure (used IV in neonates)
> **O** - **O**xidative phosphorylation uncoupling (in toxicity) + pr**O**minent CNS effects (Frontal Headache)

#### **Contraindications & Precautions**
Due to its extensive toxicity profile, indomethacin must be used with extreme caution or completely avoided in several populations:
*   **Neurological/Psychiatric:** Contraindicated in patients with [[epilepsy]], psychiatric disorders, or [[Parkinson's disease]] due to the risk of severe CNS exacerbations.
*   **Occupational Hazards:** Should not be used by machinery operators or drivers due to dizziness and ataxia.
*   **Organ Impairment:** Contraindicated in patients with pre-existing kidney disease or [[Chronic Liver Disease|liver disease]].
*   **Demographics:** Contraindicated in pregnant women and generally avoided in children. Elderly patients are at a significantly greater risk for fatal GI events and serious CNS side effects.

#### **Dosage and Administration**
*   **Oral:** Typically prescribed at 25-50 mg BD-QID (twice to four times daily).
*   **Rectal:** A nightly suppository (50 mg) can be used for patients who cannot tolerate the oral formulation.
*   **Intravenous (Neonates):** For patent ductus arteriosus, the regimen is 0.1 to 0.25 mg/kg IV every 12 hours for three doses (with the course repeated once if necessary).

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
